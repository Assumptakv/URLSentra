import joblib
import pandas as pd

from pathlib import Path
from ml_model.url_features import extract_url_features, FEATURE_NAMES


MODEL_PATH = (
    Path(__file__).resolve().parents[2]
    / "ml_model"
    / "random_forest.joblib"
)

# Load the trained model
model = joblib.load(MODEL_PATH)


def predict_url(url):
    """
    Analyze a URL using the trained Random Forest model.

    Label 0 = Phishing
    Label 1 = Legitimate
    """

    features = extract_url_features(url)

    # Keep feature order identical to model training
    input_data = pd.DataFrame(
        [[features[name] for name in FEATURE_NAMES]],
        columns=FEATURE_NAMES
    )

    prediction = int(model.predict(input_data)[0])

    probabilities = model.predict_proba(input_data)[0]
    phishing_index = list(model.classes_).index(0)

    phishing_probability = float(probabilities[phishing_index])

    if prediction == 0:
        result = "Phishing"
    else:
        result = "Legitimate"

    return {
        "url": url,
        "prediction": result,
        "label": prediction,
        "phishing_probability": round(phishing_probability, 4)
    }
