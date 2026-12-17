import joblib
import pandas as pd

from pathlib import Path
from ml_model.url_features_v5_compatible import (
    extract_url_features_v5_compatible,
    FEATURE_NAMES_V5
)


MODEL_PATH = (
    Path(__file__).resolve().parents[2]
    / "ml_model"
    / "random_forest_v5_compressed.joblib"
)

PHISHING_THRESHOLD = 0.40

# Load the V5 model.
model = joblib.load(MODEL_PATH)


def predict_url_v5(url):
    """
    Analyze a URL using the V5 Random Forest model.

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
        0 if phishing_probability >= PHISHING_THRESHOLD else 1
    )

    result = "Phishing" if prediction == 0 else "Legitimate"

    return {
        "url": url,
        "prediction": result,
        "label": prediction,
        "phishing_probability": round(phishing_probability, 4),
        "threshold": PHISHING_THRESHOLD,
        "model_version": "V5"
    }

