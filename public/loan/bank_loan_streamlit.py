"""Browser edition of the B.Tech project. Training runs offline in train.py."""

import json
import math
import struct
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Loan offer analysis", layout="wide")
st.title("Personal loan offer analysis")
st.caption("Ganesh Sirvi · B.Tech project · Historical campaign responses")
with Path("model.json").open() as f:
    data = json.load(f)


def f32(v):
    return struct.unpack("f", struct.pack("f", v))[0]


def predict_customer_loan_acceptance(row):
    values = list(map(f32, row))
    margin = 0
    for node in data["trees"]:
        while isinstance(node, list):
            feature, split, left, right = node
            node = left if values[feature] < f32(split) else right
        margin += node
    return 1 / (1 + math.exp(-margin))


st.write(
    "Which customers accepted the bank’s offer? The outcome records a customer’s response, not a bank’s credit decision."
)
module = st.radio(
    "Explore the study",
    [
        "Predictions",
        "Data preparation",
        "Customer groups",
        "Model comparison",
        "Evaluation",
    ],
    horizontal=True,
)
if module == "Predictions":
    st.caption("Try fictional profiles only. Inputs stay in this browser.")
    col1, col2 = st.columns(2)
    with col1:
        income = st.slider("Annual income ($ thousands)", 8, 224, 95)
        spend = st.slider("Monthly card spending ($ thousands)", 0.0, 10.0, 3.0, 0.1)
        family = st.slider("Household size", 1, 4, 3)
        education = st.selectbox(
            "Education",
            ["Undergraduate", "Graduate", "Advanced / professional"],
            index=1,
        )
    with col2:
        age = st.slider("Age", 23, 67, 40)
        exp = st.slider("Years of experience", 0, min(43, age - 18), min(15, age - 18))
        mortgage = st.slider("Mortgage ($ thousands)", 0, 635, 0, 5)
        cd = st.checkbox("Certificate of deposit")
        securities = st.checkbox("Securities account")
        online = st.checkbox("Online banking", True)
        card = st.checkbox("Bank-issued credit card")
    level = {"Undergraduate": 1, "Graduate": 2, "Advanced / professional": 3}[education]
    score = predict_customer_loan_acceptance(
        [
            age,
            exp,
            income,
            family,
            spend,
            level,
            mortgage,
            securities,
            cd,
            online,
            card,
            spend * 12,
            *data["defaults"][-2:],
        ]
    )
    st.metric("XGBoost response score", f"{score:.3f}")
    st.progress(score)
    st.write(
        "Predicted response at a 0.50 threshold",
        "Accept" if score >= 0.5 else "Decline",
    )
    st.caption(
        "The two ZIP frequency inputs use training medians. This class-weighted score is not a calibrated probability."
    )
elif module == "Data preparation":
    st.subheader("480 of 5,000 customers accepted the offer")
    st.progress(0.096)
    st.write(
        "I removed customer IDs, converted negative experience values to positive values and calculated annual card spending. I used the frequency of each three-digit ZIP prefix instead of a full ZIP code."
    )
    st.write(
        "The stratified split kept the 9.6% acceptance rate in both sets. The models trained on 4,000 rows and were compared on 1,000."
    )
    st.caption(
        "The original pipeline encoded ZIP frequencies before splitting and used the same holdout to select and evaluate the model. Results are exploratory."
    )
elif module == "Customer groups":
    st.subheader("Four groups found with K-means")
    for i, group in enumerate(data["clusters"], 1):
        st.write(
            f"Group {i} · {group['Customers']:,} customers · Mean income USD {group['Income']*1000:,.0f} · {group['Personal Loan']:.0%} accepted"
        )
        st.progress(group["Personal Loan"])
    st.caption(
        "Bars show the share of each group that accepted. These descriptive groups are separate from the classifier."
    )
elif module == "Model comparison":
    st.subheader("Comparing four classifiers")
    st.markdown(
        "| Model | Accuracy | Precision | Recall | F1 | ROC AUC |\n|---|---:|---:|---:|---:|---:|\n"
        + "\n".join(
            "| "
            + r["Model"]
            + " | "
            + " | ".join(
                f"{r[k]:.4f}"
                for k in ["Accuracy", "Precision", "Recall", "F1", "ROC_AUC"]
            )
            + " |"
            for r in data["metrics"]
        )
    )
    st.write(
        "XGBoost ranked first by ROC AUC. Random forest made fewer errors at the 0.50 threshold."
    )
    st.caption(
        "Scores are from one holdout split. The browser loads the trained model without retraining it."
    )
else:
    st.subheader("XGBoost on 1,000 held-out responses")
    st.markdown(
        "| Actual response | Predicted decline | Predicted accept |\n|---|---:|---:|\n| Declined | 895 | 9 |\n| Accepted | 4 | 92 |"
    )
    st.write(
        "The model identified 92 of 96 customers who accepted. It also flagged 9 who declined."
    )
    st.subheader("Top five features by model importance")
    for name, value in list(data["importance"].items())[:5]:
        st.write(f"{name} · {value:.1%}")
        st.progress(value)
    st.caption(
        "Importance describes the fitted model. It does not establish cause and effect."
    )
