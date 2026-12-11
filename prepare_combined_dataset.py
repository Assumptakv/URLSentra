import pandas as pd
from pathlib import Path

original_file = Path("data/processed/url_dataset.csv")
second_file = Path("data/raw/dataset2.csv")
output_file = Path("data/processed/combined_url_dataset.csv")

print("Loading original PhiUSIIL dataset...")
original = pd.read_csv(original_file)

original = original[["URL", "label"]].copy()
original["source"] = "PhiUSIIL"

print("Loading second dataset...")
second = pd.read_csv(second_file)

second = second[["URL", "Label"]].copy()

# Convert second dataset labels:
# Original second dataset: 0 = Legitimate, 1 = Phishing
# Standardized labels:     0 = Phishing, 1 = Legitimate
second["label"] = 1 - second["Label"]
second = second.drop(columns=["Label"])
second["source"] = "Wangchuk_2026"

# Combine both datasets
combined = pd.concat([original, second], ignore_index=True)

# Clean URL strings
combined["URL"] = combined["URL"].astype(str).str.strip()
combined = combined.dropna(subset=["URL", "label"])
combined = combined[combined["URL"] != ""]

# Validate labels
combined["label"] = pd.to_numeric(combined["label"], errors="raise").astype(int)

if not combined["label"].isin([0, 1]).all():
    raise ValueError("Unexpected label values detected.")

# Check for conflicting labels
conflicts = (
    combined.groupby("URL")["label"].nunique()
    .loc[lambda values: values > 1]
)

if len(conflicts) > 0:
    print("Conflicting URLs found:")
    print(conflicts.head(10))
    raise ValueError("Cannot combine datasets with conflicting labels.")

# Remove duplicate URLs while preserving their sources
combined = (
    combined.groupby("URL", as_index=False)
    .agg(
        label=("label", "first"),
        source=("source", lambda values: ";".join(sorted(set(values))))
    )
)

# Arrange columns
combined = combined[["URL", "label", "source"]]

# Save as a separate dataset
combined.to_csv(output_file, index=False)

print("\nCOMBINED DATASET CREATED SUCCESSFULLY")
print("Total unique URLs:", len(combined))
print("Total columns:", len(combined.columns))

print("\nLabel distribution:")
print(combined["label"].value_counts().sort_index())

print("\nSource distribution:")
print(combined["source"].value_counts())

print("\nURLs appearing in both datasets:")
print(combined["source"].str.contains(";").sum())

print("\nSaved to:", output_file)
