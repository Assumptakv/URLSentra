import pandas as pd
from pathlib import Path

input_file = Path("data/raw/PhiUSIIL_Phishing_URL_Dataset.csv")
output_file = Path("data/processed/url_dataset.csv")

print("Loading original dataset...")
df = pd.read_csv(input_file)

print("Original records:", len(df))

# Keep only the URL and target label
df = df[["URL", "label"]].copy()

# Remove missing values
df = df.dropna(subset=["URL", "label"])

# Remove duplicate URLs
df = df.drop_duplicates(subset=["URL"])

# Save the cleaned dataset
df.to_csv(output_file, index=False)

print("\nDataset preparation completed!")
print("Cleaned records:", len(df))
print("Removed duplicate URLs:", 235795 - len(df))
print("Saved to:", output_file)

print("\nLabel distribution:")
print(df["label"].value_counts().sort_index())

print("\nFirst five records:")
print(df.head())
