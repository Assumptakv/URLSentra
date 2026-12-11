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

# File locations
train_file = Path("data/processed/train_dataset.csv")
test_file = Path("data/processed/test_dataset.csv")
model_folder = Path("ml_model")

print("Loading training and testing datasets...")

train_df = pd.read_csv(train_file)
test_df = pd.read_csv(test_file)

X_train = train_df.drop(columns=["label"])
y_train = train_df["label"]

X_test = test_df.drop(columns=["label"])
y_test = test_df["label"]

print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("Number of features:", X_train.shape[1])

# Define the two machine-learning models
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

results = []

# Train and evaluate each model
for model_name, model in models.items():

    print("\n" + "=" * 60)
    print("TRAINING:", model_name)
    print("=" * 60)

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    # Get probability of phishing (label 0)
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

    print("\nEvaluation metrics:")
    print(f"Accuracy:          {accuracy:.4f}")
    print(f"Phishing precision:{precision:.4f}")
    print(f"Phishing recall:   {recall:.4f}")
    print(f"Phishing F1-score: {f1:.4f}")
    print(f"ROC-AUC:           {roc_auc:.4f}")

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

    # Save the trained model
    model_filename = model_name.lower().replace(" ", "_") + ".joblib"
    model_path = model_folder / model_filename

    joblib.dump(model, model_path)

    print("\nModel saved to:", model_path)

    results.append({
        "Model": model_name,
        "Accuracy": accuracy,
        "Phishing Precision": precision,
        "Phishing Recall": recall,
        "Phishing F1-score": f1,
        "ROC-AUC": roc_auc
    })

    # Display important features for Random Forest
    if model_name == "Random Forest":
        importance = pd.Series(
            model.feature_importances_,
            index=X_train.columns
        ).sort_values(ascending=False)

        print("\nTop 10 important features:")
        print(importance.head(10).to_string())

# Save comparison results
results_df = pd.DataFrame(results)
results_path = Path("data/processed/model_comparison.csv")
results_df.to_csv(results_path, index=False)

print("\n" + "=" * 60)
print("MODEL COMPARISON")
print("=" * 60)
print(results_df.to_string(index=False))

print("\nComparison saved to:", results_path)
print("\nModel training and evaluation completed successfully!")
