import json
import joblib
import numpy as np
import pandas as pd

from pathlib import Path

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report,
    confusion_matrix,
)

from ml_model.url_features_v5_compatible import FEATURE_NAMES_V5


# ------------------------------------------------------------
# 1. FILE LOCATIONS
# ------------------------------------------------------------

base = Path("data/processed")
model_folder = Path("ml_model")
model_folder.mkdir(parents=True, exist_ok=True)

train_file = base / "combined_train_v7_registered_domain_grouped.csv"
validation_file = base / "combined_validation_v7_registered_domain_grouped.csv"
test_file = base / "combined_test_v7_registered_domain_grouped.csv"

print("=" * 70)
print("URLSENTRA V7 REGISTERED-DOMAIN MODEL TRAINING")
print("=" * 70)


# ------------------------------------------------------------
# 2. LOAD DATASETS
# ------------------------------------------------------------

train_df = pd.read_csv(train_file)
validation_df = pd.read_csv(validation_file)
test_df = pd.read_csv(test_file)

datasets = {
    "TRAIN": train_df,
    "VALIDATION": validation_df,
    "TEST": test_df
}

for name, df in datasets.items():
    print(f"{name} records:", len(df))

    if df.empty:
        raise ValueError(f"{name} dataset is empty.")

    if not set(FEATURE_NAMES_V5).issubset(df.columns):
        raise ValueError(f"Missing expected features in {name}.")

    if not {"label", "source"}.issubset(df.columns):
        raise ValueError(f"Missing label or source in {name}.")

    if df[FEATURE_NAMES_V5].isna().any().any():
        raise ValueError(f"Missing features in {name}.")

    if not np.isfinite(
        df[FEATURE_NAMES_V5].to_numpy(dtype=float)
    ).all():
        raise ValueError(f"Non-finite feature values in {name}.")

    if not df["label"].isin([0, 1]).all():
        raise ValueError(f"Unexpected labels in {name}.")

X_train = train_df[FEATURE_NAMES_V5]
y_train = train_df["label"].astype(int)

X_validation = validation_df[FEATURE_NAMES_V5]
y_validation = validation_df["label"].astype(int)

X_test = test_df[FEATURE_NAMES_V5]
y_test = test_df["label"].astype(int)

print("\nNumber of features:", len(FEATURE_NAMES_V5))
print("Phishing label: 0")
print("Legitimate label: 1")
print("Source excluded from model inputs.")

print("\nTraining label distribution:")
print(y_train.value_counts().sort_index())

print("\nValidation label distribution:")
print(y_validation.value_counts().sort_index())

print("\nTesting label distribution:")
print(y_test.value_counts().sort_index())


# ------------------------------------------------------------
# 3. DEFINE MODELS
# ------------------------------------------------------------

models = {
    "Logistic Regression": Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", LogisticRegression(
            max_iter=2000,
            class_weight="balanced",
            random_state=42
        ))
    ]),

    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        class_weight="balanced_subsample",
        random_state=42,
        n_jobs=-1
    )
}


# ------------------------------------------------------------
# 4. HELPER FUNCTIONS
# ------------------------------------------------------------

def get_phishing_probabilities(model, X):

    phishing_index = list(model.classes_).index(0)

    return model.predict_proba(X)[:, phishing_index]


def evaluate_model(y_true, probabilities, threshold):

    predictions = np.where(
        probabilities >= threshold,
        0,
        1
    )

    auc = np.nan

    if y_true.nunique() == 2:
        auc = roc_auc_score(
            (y_true == 0).astype(int),
            probabilities
        )

    return {
        "Accuracy": accuracy_score(y_true, predictions),
        "Phishing Precision": precision_score(
            y_true,
            predictions,
            pos_label=0,
            zero_division=0
        ),
        "Phishing Recall": recall_score(
            y_true,
            predictions,
            pos_label=0,
            zero_division=0
        ),
        "Phishing F1-score": f1_score(
            y_true,
            predictions,
            pos_label=0,
            zero_division=0
        ),
        "ROC-AUC": auc,
        "Confusion Matrix": confusion_matrix(
            y_true,
            predictions,
            labels=[0, 1]
        ).tolist()
    }


# ------------------------------------------------------------
# 5. EXPERIMENT STORAGE
# ------------------------------------------------------------

validation_results = []
threshold_results = []
test_results = []
source_results = []
selected_thresholds = {}

thresholds = np.round(
    np.arange(0.05, 0.951, 0.01),
    2
)


# ------------------------------------------------------------
# 6. MODEL TRAINING
# ------------------------------------------------------------

for model_name, model in models.items():

    print("\n" + "=" * 70)
    print("TRAINING V7:", model_name)
    print("=" * 70)

    model.fit(X_train, y_train)

    print("Training completed.")

    # --------------------------------------------------------
    # 7. VALIDATION AND THRESHOLD SELECTION
    # --------------------------------------------------------

    validation_probabilities = get_phishing_probabilities(
        model,
        X_validation
    )

    baseline_metrics = evaluate_model(
        y_validation,
        validation_probabilities,
        0.50
    )

    print("\nVALIDATION RESULTS AT THRESHOLD 0.50")

    for metric, value in baseline_metrics.items():
        print(f"{metric}: {value}")

    model_threshold_results = []

    for threshold in thresholds:

        metrics = evaluate_model(
            y_validation,
            validation_probabilities,
            float(threshold)
        )

        result = {
            "Model": model_name,
            "Threshold": float(threshold),
            **{
                key: value
                for key, value in metrics.items()
                if key != "Confusion Matrix"
            }
        }

        model_threshold_results.append(result)
        threshold_results.append(result)

    best_result = max(
        model_threshold_results,
        key=lambda result: (
            result["Phishing F1-score"],
            result["Phishing Precision"],
            result["Threshold"]
        )
    )

    best_threshold = best_result["Threshold"]

    selected_thresholds[model_name] = best_threshold

    print("\nSELECTED VALIDATION THRESHOLD")
    print("Threshold:", best_threshold)

    print("Phishing precision:",
          best_result["Phishing Precision"])

    print("Phishing recall:",
          best_result["Phishing Recall"])

    print("Phishing F1-score:",
          best_result["Phishing F1-score"])

    validation_results.append({
        "Model": model_name,
        "Threshold": best_threshold,
        **{
            key: value
            for key, value in best_result.items()
            if key not in ["Model", "Threshold"]
        }
    })

    # --------------------------------------------------------
    # 8. FINAL TEST EVALUATION
    # --------------------------------------------------------

    print("\nFINAL V7 TEST EVALUATION")
    print("Selected threshold:", best_threshold)

    test_probabilities = get_phishing_probabilities(
        model,
        X_test
    )

    test_metrics = evaluate_model(
        y_test,
        test_probabilities,
        best_threshold
    )

    for metric, value in test_metrics.items():
        print(f"{metric}: {value}")

    test_predictions = np.where(
        test_probabilities >= best_threshold,
        0,
        1
    )

    print("\nClassification report:")

    print(classification_report(
        y_test,
        test_predictions,
        labels=[0, 1],
        target_names=["Phishing", "Legitimate"],
        zero_division=0
    ))

    test_results.append({
        "Model": model_name,
        "Threshold": best_threshold,
        **{
            key: value
            for key, value in test_metrics.items()
            if key != "Confusion Matrix"
        }
    })

    # --------------------------------------------------------
    # 9. SOURCE-SPECIFIC TEST EVALUATION
    # --------------------------------------------------------

    print("\nSOURCE-SPECIFIC TEST EVALUATION")

    for source_name in sorted(test_df["source"].unique()):

        source_mask = (
            test_df["source"] == source_name
        ).to_numpy()

        source_y = y_test.iloc[np.where(source_mask)[0]]

        source_probabilities = test_probabilities[source_mask]

        source_metrics = evaluate_model(
            source_y,
            source_probabilities,
            best_threshold
        )

        print("\nSource:", source_name)
        print("Records:", len(source_y))

        for metric, value in source_metrics.items():
            print(f"{metric}: {value}")

        source_results.append({
            "Model": model_name,
            "Source": source_name,
            "Records": len(source_y),
            "Threshold": best_threshold,
            **{
                key: value
                for key, value in source_metrics.items()
                if key != "Confusion Matrix"
            }
        })

    # --------------------------------------------------------
    # 10. SAVE V7 MODELS
    # --------------------------------------------------------

    filename = (
        model_name.lower().replace(" ", "_")
        + "_v7_registered_domain_grouped.joblib"
    )

    model_path = model_folder / filename

    joblib.dump(model, model_path, compress=3)

    print("\nSaved model:", model_path)

    # Random Forest feature importance.
    if model_name == "Random Forest":

        importance = pd.Series(
            model.feature_importances_,
            index=FEATURE_NAMES_V5
        ).sort_values(ascending=False)

        importance.to_csv(
            base / "feature_importance_v7.csv",
            header=["Importance"]
        )

        print("\nTOP 10 IMPORTANT FEATURES")
        print(importance.head(10).to_string())


# ------------------------------------------------------------
# 11. SAVE EXPERIMENT RESULTS
# ------------------------------------------------------------

pd.DataFrame(validation_results).to_csv(
    base / "model_comparison_v7_validation.csv",
    index=False
)

pd.DataFrame(threshold_results).to_csv(
    base / "threshold_comparison_v7_validation.csv",
    index=False
)

pd.DataFrame(test_results).to_csv(
    base / "model_comparison_v7_test.csv",
    index=False
)

pd.DataFrame(source_results).to_csv(
    base / "source_evaluation_v7_test.csv",
    index=False
)

threshold_file = base / "model_thresholds_v7.json"

with open(threshold_file, "w", encoding="utf-8") as file:
    json.dump(selected_thresholds, file, indent=4)


# ------------------------------------------------------------
# 12. DISPLAY FINAL COMPARISON
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("V7 VALIDATION COMPARISON")
print("=" * 70)

print(pd.DataFrame(validation_results).to_string(index=False))

print("\n" + "=" * 70)
print("V7 FINAL TEST COMPARISON")
print("=" * 70)

print(pd.DataFrame(test_results).to_string(index=False))

print("\nSAVED RESULTS:")
print("model_comparison_v7_validation.csv")
print("threshold_comparison_v7_validation.csv")
print("model_comparison_v7_test.csv")
print("source_evaluation_v7_test.csv")
print("feature_importance_v7.csv")
print("model_thresholds_v7.json")

print("\nV7 TRAINING COMPLETED SUCCESSFULLY.")
print("Test data was not used for threshold selection.")
print("V5 and V6 models and datasets were preserved.")

