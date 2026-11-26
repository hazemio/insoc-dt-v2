# Machine Learning

ML is a **second detection layer**; it does not replace Suricata rules.

Pipeline: Traffic → Feature extraction → Cleaning → Train/Test split → Training → Evaluation → Prediction.

```
ml/
  data/        # datasets (git-ignored; document the source and download steps below)
  models/      # trained models (git-ignored)
  notebooks/   # exploration
  src/         # reusable code: features.py, train.py, evaluate.py, predict.py
  tests/
```

## Datasets
Document here: name, link, license, how to download (e.g. CIC-IDS2017 / UNSW-NB15) and any lab-generated data.

## Models to compare
Random Forest (baseline), Decision Tree, Logistic Regression, XGBoost.

## Required metrics
Accuracy, Precision, Recall, F1, confusion matrix, false-positive rate, inference time.
Always report on a held-out test set; never tune on it.
