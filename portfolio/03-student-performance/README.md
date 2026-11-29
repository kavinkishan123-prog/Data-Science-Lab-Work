# Student Performance: final-grade regression

Estimates final Mathematics grade (`G3`) using the prior-period grades and study/attendance fields. A deterministic holdout, least-squares model, and training-mean baseline keep the comparison easy to reproduce. The project reports MAE, RMSE, and R² rather than only a single accuracy score.

## Run

```bash
python analyze.py
```

Requires Python, pandas, and NumPy. `data/student-mat.csv` is included under CC BY 4.0 with attribution. It is the Mathematics course file from the [UCI Student Performance dataset](https://archive.ics.uci.edu/dataset/320/student%2Bperformance), DOI [10.24432/C5TG7T](https://doi.org/10.24432/C5TG7T); cite Cortez (2008), UCI Machine Learning Repository. On seed 42, a 79-row holdout achieved **1.10 grade-point MAE** and **R² 0.824**, versus **3.66 MAE** for the training-mean baseline.

## Interpretation limits

The dataset has 395 students from two Portuguese schools. G1 and G2 are earlier grades; the model is meaningful only when those grades are available. Results describe this sample, do not establish what causes academic outcomes, and should not be used for student selection or other high-stakes decisions.
