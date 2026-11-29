# Titanic: passenger survival baseline

Uses a deterministic stratified holdout and a small logistic-regression model implemented with NumPy. Training-set medians and mode fill missing age, fare, and embarkation values; numeric features are standardized using training rows only. Results include accuracy, precision, recall, F1, and ROC AUC, alongside a majority-class baseline.

## Run

```bash
python download_data.py
python analyze.py
```

Requires Python, pandas, and NumPy. The CSV is downloaded on demand and is not committed here.

## Source and limits

The sample table comes from the [seaborn-data repository](https://github.com/mwaskom/seaborn-data/blob/71e2436a092d714350de0fc409ca8a8714e7e78f/titanic.csv). On seed 42, the stratified 178-row holdout reached **80.9% accuracy** and **0.884 ROC AUC**, against **61.6%** majority-class accuracy. This is a historical passenger sample, not a representative or current population. Name, ticket, cabin, and survival-related post-event information are excluded from the features. The model is for learning only and does not support causal or modern safety conclusions.
