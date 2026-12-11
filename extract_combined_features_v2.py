import pandas as pd
from pathlib import Path
from ml_model.url_features_v2 import extract_url_features, FEATURE_NAMES

input_file = Path("data/processed/cleaned_combined_url_dataset.csv")
output_file = Path("data/processed/combined_url_features_v2.csv")

print("Loading cleaned combined dataset...")
df = pd.read_csv(input_file)

print("Extracting URL features...")
features = df["URL"].apply(extract_url_features)

feature_df = pd.DataFrame(features.tolist())

# Preserve labels and source information
feature_df["label"] = df["label"].values
feature_df["source"] = df["source"].values

# Arrange columns
feature_df = feature_df[FEATURE_NAMES + ["label", "source"]]

print("Saving extracted features...")
feature_df.to_csv(output_file, index=False)

print("\nFEATURE EXTRACTION COMPLETED")
print("Total records:", len(feature_df))
print("Total features:", len(FEATURE_NAMES))
print("Output columns:", len(feature_df.columns))
print("Missing values:", feature_df.isna().sum().sum())
print("Saved to:", output_file)
