import pandas as pd
from pathlib import Path

file_path = Path("data/raw/PhiUSIIL_Phishing_URL_Dataset.csv")

print("Loading dataset...")
df = pd.read_csv(file_path)

print("\n--- DATASET QUALITY REPORT ---")
print("Total rows:", len(df))
print("Total columns:", len(df.columns))

print("\nMissing URLs:", df["URL"].isna().sum())
print("Duplicate URLs:", df["URL"].duplicated().sum())
print("Missing labels:", df["label"].isna().sum())

print("\nLabel values:")
print(df["label"].value_counts(dropna=False).sort_index())

print("\nUnique labels:", sorted(df["label"].dropna().unique()))

print("\nFirst five URLs:")
print(df["URL"].head().to_string(index=False))

print("\nDataset inspection completed.")
