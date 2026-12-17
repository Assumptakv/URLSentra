import json
import joblib
import pandas as pd

from pathlib import Path

from ml_model.url_features_v5_compatible import (
    extract_url_features_v5_compatible,
    FEATURE_NAMES_V5
)


# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# V7 trained model
MODEL_PATH = (
    BASE_DIR
    / "ml_model"
    / "random_forest_v7_registered_domain_grouped.joblib"
)

# V7 deployment threshold configuration
THRESHOLD_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "model_thresholds_v7.json"
)

# Load threshold configuration
with open(THRESHOLD_PATH, "r", encoding="utf-8-sig") as file:
    thresholds = json.load(file)

PHISHING_THRESHOLD = float(thresholds["Random Forest"])

# Load trained V7 model
model = joblib.load(MODEL_PATH)

# Verify model and feature compatibility
if list(model.feature_names_in_) != FEATURE_NAMES_V5:
    raise ValueError(
        "V7 model feature names do not match the URL feature extractor."
    )

if 0 not in model.classes_:
    raise ValueError("V7 model does not contain the phishing class (0).")


def predict_url_v7(url):
    """
    Analyze a URL using the V7 Random Forest model.

    Label 0 = Phishing
    Label 1 = Legitimate
    """

    features = extract_url_features_v5_compatible(url)

    input_data = pd.DataFrame(
        [[features[name] for name in FEATURE_NAMES_V5]],
        columns=FEATURE_NAMES_V5
    )

    probabilities = model.predict_proba(input_data)[0]

    phishing_index = list(model.classes_).index(0)

    phishing_probability = float(
        probabilities[phishing_index]
    )

    prediction = (
        0
        if phishing_probability >= PHISHING_THRESHOLD
        else 1
    )

    result = "Phishing" if prediction == 0 else "Legitimate"

    return {
        "url": url,
        "prediction": result,
        "label": prediction,
        "phishing_probability": round(phishing_probability, 4),
        "threshold": PHISHING_THRESHOLD,
        "model_version": "V7"
    }
