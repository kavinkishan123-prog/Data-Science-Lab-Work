"""A small logistic-regression survival baseline, implemented with NumPy."""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent


def score_metrics(y, p):
    pred = (p >= 0.5).astype(int)
    tp = int(((y == 1) & (pred == 1)).sum())
    fp = int(((y == 0) & (pred == 1)).sum())
    fn = int(((y == 1) & (pred == 0)).sum())
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    positive_scores = p[y == 1]
    negative_scores = p[y == 0]
    comparisons = positive_scores[:, None] - negative_scores[None, :]
    auc = float(((comparisons > 0).sum() + 0.5 * (comparisons == 0).sum()) / comparisons.size)
    return {"accuracy": float((pred == y).mean()), "precision_survived": precision, "recall_survived": recall, "f1_survived": f1, "roc_auc": float(auc)}


def main():
    df = pd.read_csv(ROOT / "data" / "titanic.csv")
    required = {"survived", "pclass", "sex", "age", "sibsp", "parch", "fare", "embarked"}
    if not required.issubset(df.columns):
        raise ValueError("Unexpected Titanic columns")
    rng = np.random.default_rng(42)
    labels = df["survived"].to_numpy(dtype=int)
    train_idx, test_idx = [], []
    for label in (0, 1):
        idx = np.flatnonzero(labels == label)
        idx = rng.permutation(idx)
        n_test = max(1, round(len(idx) * 0.2))
        test_idx.extend(idx[:n_test]); train_idx.extend(idx[n_test:])
    train_idx, test_idx = np.array(train_idx), np.array(test_idx)
    train = df.iloc[train_idx].copy(); test = df.iloc[test_idx].copy()
    age_median = float(train["age"].median())
    fare_median = float(train["fare"].median())
    embarked_mode = str(train["embarked"].mode().iloc[0])
    def design(frame):
        x = pd.DataFrame({
            "pclass": frame["pclass"].astype(float), "age": frame["age"].fillna(age_median).astype(float),
            "sibsp": frame["sibsp"].astype(float), "parch": frame["parch"].astype(float),
            "fare": frame["fare"].fillna(fare_median).astype(float),
            "sex_male": frame["sex"].eq("male").astype(float),
        })
        embarked = frame["embarked"].fillna(embarked_mode)
        x["embarked_Q"] = embarked.eq("Q").astype(float)
        x["embarked_S"] = embarked.eq("S").astype(float)
        return x.to_numpy()
    x_train, x_test = design(train), design(test)
    means, stds = x_train.mean(axis=0), x_train.std(axis=0)
    stds[stds == 0] = 1
    x_train, x_test = (x_train - means) / stds, (x_test - means) / stds
    x_train = np.column_stack([np.ones(len(x_train)), x_train])
    x_test = np.column_stack([np.ones(len(x_test)), x_test])
    y_train, y_test = labels[train_idx], labels[test_idx]
    weights = np.zeros(x_train.shape[1])
    for _ in range(2000):
        z = np.clip(x_train @ weights, -30, 30)
        prob = 1 / (1 + np.exp(-z))
        grad = x_train.T @ (prob - y_train) / len(y_train)
        grad[1:] += 0.01 * weights[1:]
        weights -= 0.08 * grad
    prob = 1 / (1 + np.exp(-np.clip(x_test @ weights, -30, 30)))
    result = {
        "dataset": "Titanic passenger survival sample", "rows": int(len(df)),
        "train_rows": int(len(train_idx)), "test_rows": int(len(test_idx)), "seed": 42,
        "missing_age": int(df["age"].isna().sum()), "survival_rate": float(labels.mean()),
        "logistic_regression": score_metrics(y_test, prob),
        "majority_class_accuracy": float(max(y_train.mean(), 1 - y_train.mean())),
        "features": ["passenger class", "sex", "age", "siblings/spouses", "parents/children", "fare", "embarkation port"],
        "limitations": ["This is a historical passenger sample, not a general model of survival.", "The sample is small and model metrics vary with split choice.", "No causal or modern safety conclusions should be drawn."],
    }
    out = ROOT / "results"; out.mkdir(exist_ok=True)
    (out / "metrics.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    pd.DataFrame({"actual_survived": y_test, "predicted_probability": prob, "predicted_survived": (prob >= .5).astype(int)}).to_csv(out / "holdout_predictions.csv", index=False)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
