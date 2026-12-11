import pandas as pd
import joblib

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

train_file = Path("data/processed/combined_train_v2.csv")
test_file = Path("data/processed/combined_test_v2.csv")
model_folder = Path("ml_model")
model_folder.mkdir(parents=True, exist_ok=True)

print("Loading datasets for V3 experiment...")

train_df = pd.read_csv(train_file)
test_df = pd.read_csv(test_file)

# Remove HTTPS from the model features.
# Keep source only for separate evaluation.
X_train = train_df.drop(columns=["label", "source", "is_https"])
y_train = train_df["label"]

X_test = test_df.drop(columns=["label", "source", "is_https"])
y_test = test_df["label"]

if list(X_train.columns) != list(X_test.columns):
    raise ValueError("Training and testing features do not match.")

if X_train.isna().any().any() or X_test.isna().any().any():
    raise ValueError("Missing feature values detected.")

print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("Number of URL features:", X_train.shape[1])
print("Removed feature: is_https")
print("Source column excluded from model inputs.")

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

overall_results = []
source_results = []

for model_name, model in models.items():

    print("\n" + "=" * 60)
    print("TRAINING V3:", model_name)
    print("=" * 60)

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    phishing_index = list(model.classes_).index(0)
    phishing_probabilities = model.predict_proba(X_test)[:, phishing_index]

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions, pos_label=0)
    recall = recall_score(y_test, predictions, pos_label=0)
    f1 = f1_score(y_test, predictions, pos_label=0)
    roc_auc = roc_auc_score(
        (y_test == 0).astype(int),
        phishing_probabilities
    )

    print("\nOverall evaluation metrics:")
    print(f"Accuracy:           {accuracy:.4f}")
    print(f"Phishing precision: {precision:.4f}")
    print(f"Phishing recall:    {recall:.4f}")
    print(f"Phishing F1-score:  {f1:.4f}")
    print(f"ROC-AUC:            {roc_auc:.4f}")

    print("\nClassification report:")
    print(classification_report(
        y_test,
        predictions,
        labels=[0, 1],
        target_names=["Phishing", "Legitimate"],
        zero_division=0
    ))

    print("Confusion matrix (actual rows, predicted columns):")
    print(confusion_matrix(y_test, predictions, labels=[0, 1]))

    model_filename = model_name.lower().replace(" ", "_") + "_v3.joblib"
    model_path = model_folder / model_filename
    joblib.dump(model, model_path)

    print("\nV3 model saved to:", model_path)

    overall_results.append({
        "Model": model_name,
        "Accuracy": accuracy,
        "Phishing Precision": precision,
        "Phishing Recall": recall,
        "Phishing F1-score": f1,
        "ROC-AUC": roc_auc
    })

    print("\nSOURCE-SPECIFIC EVALUATION:")

    prediction_series = pd.Series(predictions, index=test_df.index)
    probability_series = pd.Series(
        phishing_probabilities,
        index=test_df.index
    )

    for source_name in sorted(test_df["source"].unique()):

        source_mask = test_df["source"] == source_name

        source_y = y_test.loc[source_mask]
        source_predictions = prediction_series.loc[source_mask]
        source_probabilities = probability_series.loc[source_mask]

        source_accuracy = accuracy_score(source_y, source_predictions)
        source_precision = precision_score(
            source_y, source_predictions, pos_label=0, zero_division=0
        )
        source_recall = recall_score(
            source_y, source_predictions, pos_label=0, zero_division=0
        )
        source_f1 = f1_score(
            source_y, source_predictions, pos_label=0, zero_division=0
        )
        source_auc = roc_auc_score(
            (source_y == 0).astype(int),
            source_probabilities
        )

        print("\nSource:", source_name)
        print("Records:", len(source_y))
        print(f"Accuracy: {source_accuracy:.4f}")
        print(f"Phishing precision: {source_precision:.4f}")
        print(f"Phishing recall: {source_recall:.4f}")
        print(f"Phishing F1-score: {source_f1:.4f}")
        print(f"ROC-AUC: {source_auc:.4f}")

        source_results.append({
            "Model": model_name,
            "Source": source_name,
            "Records": len(source_y),
            "Accuracy": source_accuracy,
            "Phishing Precision": source_precision,
            "Phishing Recall": source_recall,
            "Phishing F1-score": source_f1,
            "ROC-AUC": source_auc
        })

    if model_name == "Random Forest":

        importance = pd.Series(
            model.feature_importances_,
            index=X_train.columns
        ).sort_values(ascending=False)

        print("\nTop 10 important features:")
        print(importance.head(10).to_string())

        importance.to_csv(
            "data/processed/feature_importance_v3.csv",
            header=["Importance"]
        )

overall_df = pd.DataFrame(overall_results)
overall_df.to_csv(
    "data/processed/model_comparison_v3.csv",
    index=False
)

source_df = pd.DataFrame(source_results)
source_df.to_csv(
    "data/processed/source_evaluation_v3.csv",
    index=False
)

print("\n" + "=" * 60)
print("V3 MODEL COMPARISON")
print("=" * 60)
print(overall_df.to_string(index=False))

print("\nOverall results saved to model_comparison_v3.csv")
print("Source results saved to source_evaluation_v3.csv")
print("Feature importance saved to feature_importance_v3.csv")
print("\nV3 experiment completed successfully!")
