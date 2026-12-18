# Personal loan offer acceptance

[Try the interactive demo](https://ganesh-sirvi-portfolio.netlify.app/loan/) · [Open the Streamlit analysis](https://ganesh-sirvi-portfolio.netlify.app/loan/streamlit.html)

My academic project studied customer responses to a personal loan campaign. The target records whether a customer accepted an offer. The data does not describe loan approval or repayment.

The dataset contains 5,000 customers, including 480 who accepted. I compared logistic regression, an RBF support vector machine, random forest and XGBoost on a stratified 80/20 split. XGBoost ranked first by ROC AUC. At a threshold of 0.50, it identified 92 true positives, 895 true negatives, 9 false positives and 4 false negatives. Random forest had the highest accuracy.

## How to run the demo

From this directory run `python -m http.server 8080` and open the root page. The quick demo scores fictional profiles using the same 400 trees as the Python app. To run the Python dashboard directly, install Streamlit and run `streamlit run bank_loan_streamlit.py`.

The hosted version uses stlite to run Streamlit in a browser. Training happens offline so visitors need no uploads. The two ZIP frequency features are fixed at training medians. The raw workbook and serialized Python model are excluded.

## Reproducing the analysis

With the original academic workbook, run `python train.py /path/to/loan_data.xlsx`. The script reads the Data sheet, checks the exported scorer against the test predictions and writes model.json. Training used pandas 2.2.3, NumPy 2.3.5, scikit-learn 1.8.0, xgboost-cpu 3.4.1 and openpyxl. The displayed summaries describe the original experiment.

The original preprocessing calculated ZIP frequencies before splitting and encoded them twice. Model selection and reporting used the same holdout. A follow-up study should fit preprocessing on the training set, remove the duplicate feature and reserve an independent test set. The scores are for exploring this dataset only.
