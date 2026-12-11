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

train_df = pd.read_csv(train_file)
test_df = pd.read_csv(test_file)

removed_features = ["label", "source", "is_https", "url_length", "path_length"]

X_train = train_df.drop(columns=removed_features)
y_train = train_df["label"]

X_test = test_df.drop(columns=removed_features)
y_test = test_df["label"]

if list(X_train.columns) != list(X_test.columns):
    raise ValueError("Training and testing features do not match.")

if X_train.isna().any().any() or X_test.isna().any().any():
    raise ValueError("Missing feature values detected.")

print("V4 EXPERIMENT: FEATURE ABLATION")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("Number of features:", X_train.shape[1])
print("Removed: is_https, url_length, path_length")
print("Retained hostname_length:", "hostname_length" in X_train.columns)
print("Source excluded from model inputs.")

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
    print("TRAINING V4:", model_name)
    print("=" * 60)

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    phishing_index = list(model.classes_).index(0)
    probabilities = model.predict_proba(X_test)[:, phishing_index]

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions, pos_label=0)
    recall = recall_score(y_test, predictions, pos_label=0)
    f1 = f1_score(y_test, predictions, pos_label=0)
    roc_auc = roc_auc_score((y_test == 0).astype(int), probabilities)

    print("\nOverall evaluation:")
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

    print("Confusion matrix:")
    print(confusion_matrix(y_test, predictions, labels=[0, 1]))

    model_filename = model_name.lower().replace(" ", "_") + "_v4.joblib"
    model_path = Path("ml_model") / model_filename
    joblib.dump(model, model_path)

    print("Model saved:", model_path)

    overall_results.append({
        "Model": model_name,
        "Accuracy": accuracy,
        "Phishing Precision": precision,
        "Phishing Recall": recall,
        "Phishing F1-score": f1,
        "ROC-AUC": roc_auc
    })

    prediction_series = pd.Series(predictions, index=test_df.index)
    probability_series = pd.Series(probabilities, index=test_df.index)

    print("\nSOURCE-SPECIFIC EVALUATION:")

    for source_name in sorted(test_df["source"].unique()):

        mask = test_df["source"] == source_name

        source_y = y_test.loc[mask]
        source_predictions = prediction_series.loc[mask]
        source_probabilities = probability_series.loc[mask]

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
            "data/processed/feature_importance_v4.csv",
            header=["Importance"]
        )

pd.DataFrame(overall_results).to_csv(
    "data/processed/model_comparison_v4.csv",
    index=False
)

pd.DataFrame(source_results).to_csv(
    "data/processed/source_evaluation_v4.csv",
    index=False
)

print("\nV4 experiment completed successfully.")
print("Saved model comparison and source evaluation results.")
