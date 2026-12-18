"""Offline training pipeline adapted from the original Streamlit project."""

from pathlib import Path
import json
import sys
import numpy as np
import pandas as pd
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    ConfusionMatrixDisplay,
    RocCurveDisplay,
    classification_report,
)
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.cluster import KMeans

TARGET = "Personal Loan"


def evaluate_classifier(name, model, Xtr, Xte, ytr, yte, scaled=False):
    if scaled:
        model.fit(Xtr, ytr)
        proba = model.predict_proba(Xte)[:, 1]
        pred = (proba >= 0.5).astype(int)
    else:
        model.fit(Xtr, ytr)
        proba = model.predict_proba(Xte)[:, 1]
        pred = (proba >= 0.5).astype(int)

    acc = accuracy_score(yte, pred)
    prec = precision_score(yte, pred, zero_division=0)
    rec = recall_score(yte, pred, zero_division=0)
    f1 = f1_score(yte, pred, zero_division=0)
    auc = roc_auc_score(yte, proba)

    return {
        "Model": name,
        "Accuracy": acc,
        "Precision": prec,
        "Recall": rec,
        "F1": f1,
        "ROC_AUC": auc,
    }


def build_pipeline(raw_df):
    df = raw_df.copy()
    preprocessing_notes = []

    # 1) Basic Cleaning
    if "ID" in df.columns:
        df.drop(columns=["ID"], inplace=True)
        preprocessing_notes.append("Dropped column: ID")

    if "CCAvg" in df.columns:
        df["CCAvg_Annual"] = df["CCAvg"] * 12
        preprocessing_notes.append("Created CCAvg_Annual = CCAvg * 12")

    if "Zip Code" in df.columns:
        df["Zip Code"] = (
            df["Zip Code"].astype(str).str.replace(r"\.0$", "", regex=True).str.zfill(5)
        )
        df["ZIP_Prefix_3"] = df["Zip Code"].str[:3]
        zip_freq = df["ZIP_Prefix_3"].value_counts(normalize=True)
        df["ZIP_Prefix_3_Freq"] = df["ZIP_Prefix_3"].map(zip_freq)
        df.drop(columns=["Zip Code"], inplace=True)
        preprocessing_notes.append(
            "ZIP handling: created ZIP_Prefix_3 + ZIP_Prefix_3_Freq, dropped Zip Code"
        )

    if "Experience" in df.columns:
        df["Experience"] = df["Experience"].apply(
            lambda x: abs(x) if pd.notna(x) else x
        )
        preprocessing_notes.append("Converted negative Experience values to absolute")

    df_eda = df.copy()

    # 2) EDA stats
    missing_count = df_eda.isna().sum()
    missing_pct = (df_eda.isna().mean() * 100).round(2)
    missing_df = pd.DataFrame(
        {"missing_count": missing_count, "missing_pct": missing_pct}
    ).sort_values("missing_pct", ascending=False)

    if TARGET not in df_eda.columns:
        raise ValueError(f"Target column '{TARGET}' not found in uploaded dataset.")

    target_count = df_eda[TARGET].value_counts()
    target_pct = df_eda[TARGET].value_counts(normalize=True).mul(100).round(2)

    uni_cols = [
        c
        for c in ["Income", "CCAvg_Annual", "CCAvg", "Age", "Experience", "Mortgage"]
        if c in df_eda.columns
    ]
    outlier_cols = [
        c
        for c in ["Income", "Mortgage", "CCAvg_Annual", "CCAvg"]
        if c in df_eda.columns
    ]

    # 3) Preprocessing + Feature Engineering
    for c in df.columns:
        if df[c].isna().sum() > 0:
            if pd.api.types.is_numeric_dtype(df[c]):
                df[c] = df[c].fillna(df[c].median())
            else:
                df[c] = df[c].fillna(df[c].mode().iloc[0])

    obj_cols = df.select_dtypes(include=["object"]).columns.tolist()
    low_card, high_card = [], []
    if obj_cols:
        low_card = [c for c in obj_cols if df[c].nunique() <= 10]
        high_card = [c for c in obj_cols if df[c].nunique() > 10]

        if high_card:
            for c in high_card:
                freq = df[c].value_counts(normalize=True)
                df[c + "_freq"] = df[c].map(freq)
            df.drop(columns=high_card, inplace=True)

        if low_card:
            df = pd.get_dummies(df, columns=low_card, drop_first=True)

    # 4) Train/Test Split
    X = df.drop(columns=[TARGET])
    y = df[TARGET].astype(int)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # 5) Train Models
    models = {}
    models["Logistic Regression"] = LogisticRegression(
        max_iter=2000, class_weight="balanced", random_state=42
    )
    models["SVM (RBF)"] = SVC(
        kernel="rbf", probability=True, class_weight="balanced", random_state=42
    )
    models["Random Forest"] = RandomForestClassifier(
        n_estimators=300,
        max_depth=None,
        min_samples_split=2,
        random_state=42,
        class_weight="balanced_subsample",
    )

    xgb_available = True
    try:
        from xgboost import XGBClassifier
    except Exception:
        xgb_available = False

    if xgb_available:
        pos = (y_train == 1).sum()
        neg = (y_train == 0).sum()
        scale_pos_weight = (neg / pos) if pos > 0 else 1.0

        models["XGBoost"] = XGBClassifier(
            n_estimators=400,
            max_depth=4,
            learning_rate=0.05,
            subsample=0.9,
            colsample_bytree=0.9,
            reg_lambda=1.0,
            random_state=42,
            eval_metric="logloss",
            scale_pos_weight=scale_pos_weight,
        )

    # 6) Evaluation + Comparison
    results = []
    results.append(
        evaluate_classifier(
            "Logistic Regression",
            models["Logistic Regression"],
            X_train_scaled,
            X_test_scaled,
            y_train,
            y_test,
            scaled=True,
        )
    )
    results.append(
        evaluate_classifier(
            "SVM (RBF)",
            models["SVM (RBF)"],
            X_train_scaled,
            X_test_scaled,
            y_train,
            y_test,
            scaled=True,
        )
    )
    results.append(
        evaluate_classifier(
            "Random Forest",
            models["Random Forest"],
            X_train,
            X_test,
            y_train,
            y_test,
            scaled=False,
        )
    )
    if xgb_available:
        results.append(
            evaluate_classifier(
                "XGBoost",
                models["XGBoost"],
                X_train,
                X_test,
                y_train,
                y_test,
                scaled=False,
            )
        )

    results_df = (
        pd.DataFrame(results)
        .sort_values("ROC_AUC", ascending=False)
        .reset_index(drop=True)
    )
    best_model_name = results_df.loc[0, "Model"]
    best_model = models[best_model_name]

    if best_model_name in ["Logistic Regression", "SVM (RBF)"]:
        best_model.fit(X_train_scaled, y_train)
        y_pred_best = best_model.predict(X_test_scaled)
    else:
        best_model.fit(X_train, y_train)
        y_pred_best = best_model.predict(X_test)

    class_report = classification_report(y_test, y_pred_best)

    # 7) Feature Importance
    explain_model = None
    explain_name = None
    feature_importance = None

    if best_model_name in ["Random Forest", "XGBoost"]:
        explain_model = best_model
        explain_name = best_model_name
    else:
        explain_model = models["Random Forest"]
        explain_name = "Random Forest (for Feature Importance)"
        explain_model.fit(X_train, y_train)

    if hasattr(explain_model, "feature_importances_"):
        feature_importance = pd.Series(
            explain_model.feature_importances_, index=X.columns
        ).sort_values(ascending=False)

    # 9) Clustering
    cluster_features = [
        c
        for c in [
            "Income",
            "CCAvg_Annual",
            "Family",
            "Education",
            "Mortgage",
            "CD Account",
        ]
        if c in df.columns
    ]
    cluster_counts = None
    cluster_profile = None
    if len(cluster_features) > 0:
        cluster_df = df[cluster_features].copy()
        cluster_scaler = StandardScaler()
        cluster_scaled = cluster_scaler.fit_transform(cluster_df)

        k = 4
        kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
        clusters = kmeans.fit_predict(cluster_scaled)
        df["Cluster"] = clusters

        cluster_counts = df["Cluster"].value_counts()
        cluster_profile = (
            df.groupby("Cluster")[cluster_features + [TARGET]].mean().round(2)
        )

    return {
        "raw_df": raw_df,
        "df_eda": df_eda,
        "df_model": df,
        "preprocessing_notes": preprocessing_notes,
        "missing_df": missing_df,
        "target_count": target_count,
        "target_pct": target_pct,
        "uni_cols": uni_cols,
        "outlier_cols": outlier_cols,
        "obj_cols": obj_cols,
        "low_card": low_card,
        "high_card": high_card,
        "X": X,
        "y": y,
        "X_train": X_train,
        "X_test": X_test,
        "y_train": y_train,
        "y_test": y_test,
        "X_train_scaled": X_train_scaled,
        "X_test_scaled": X_test_scaled,
        "scaler": scaler,
        "models": models,
        "xgb_available": xgb_available,
        "results_df": results_df,
        "best_model_name": best_model_name,
        "best_model": best_model,
        "class_report": class_report,
        "feature_importance": feature_importance,
        "explain_name": explain_name,
        "cluster_counts": cluster_counts,
        "cluster_profile": cluster_profile,
    }


if __name__ == "__main__":
    raw = pd.read_excel(sys.argv[1], sheet_name="Data")
    pipe = build_pipeline(raw)
    print(pipe["results_df"])
    m = pipe["models"]["XGBoost"]
    model = json.loads(m.get_booster().save_raw(raw_format="json"))["learner"]
    assert model["learner_model_param"]["base_score"] == "[5E-1]"

    def pack(t, i=0):
        l, r = t["left_children"][i], t["right_children"][i]
        v = t["split_conditions"][i]
        return v if l == -1 else [t["split_indices"][i], v, pack(t, l), pack(t, r)]

    trees = [pack(t) for t in model["gradient_booster"]["model"]["trees"]]

    def leaf(t, x):
        while isinstance(t, list):
            t = t[2 if x[t[0]] < np.float32(t[1]) else 3]
        return t

    def predict(x):
        return 1 / (1 + np.exp(-sum(leaf(t, x) for t in trees)))

    xt = pipe["X_test"]
    yp = np.array([predict(x) for x in xt.to_numpy(dtype=np.float32)])
    assert np.max(abs(yp - m.predict_proba(xt)[:, 1])) < 0.00001
    med = pipe["X_train"].median().tolist()
    info = dict(
        trees=trees,
        defaults=med,
        metrics=pipe["results_df"].round(6).to_dict("records"),
        matrix=confusion_matrix(pipe["y_test"], yp >= 0.5).tolist(),
        clusters=pipe["cluster_profile"]
        .assign(Customers=pipe["cluster_counts"])
        .to_dict("records"),
        importance=pipe["feature_importance"].round(4).to_dict(),
        counts=pipe["y"].value_counts().sort_index().tolist(),
    )
    Path(__file__).with_name("model.json").write_text(
        json.dumps(info, separators=(",", ":"))
    )
