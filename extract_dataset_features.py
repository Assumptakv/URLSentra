import pandas as pd
from pathlib import Path

from ml_model.url_features import extract_url_features, FEATURE_NAMES

input_file = Path("data/processed/url_dataset.csv")
output_file = Path("data/processed/url_features.csv")

print("Loading cleaned dataset...")
df = pd.read_csv(input_file)

print("Extracting features from", len(df), "URLs...")
feature_records = [
    extract_url_features(url)
    for url in df["URL"]
]

features_df = pd.DataFrame(
    feature_records,
    columns=FEATURE_NAMES
)

# Add the original target labels
features_df["label"] = df["label"].values

# Save the numerical feature dataset
features_df.to_csv(output_file, index=False)

print("\nFeature extraction completed!")
print("Total records:", len(features_df))
print("Total features:", len(FEATURE_NAMES))
print("Output columns:", len(features_df.columns))
print("Saved to:", output_file)

print("\nLabel distribution:")
print(features_df["label"].value_counts().sort_index())

print("\nFirst five records:")
print(features_df.head())

print("\nMissing values:", features_df.isna().sum().sum())
print("\nFeature extraction process finished successfully.")
