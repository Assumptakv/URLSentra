import pandas as pd
from pathlib import Path
from urllib.parse import urlsplit

input_file = Path("data/processed/combined_url_dataset.csv")
output_file = Path("data/processed/cleaned_combined_url_dataset.csv")

print("Loading combined dataset...")
df = pd.read_csv(input_file)

# Correct URLs containing four slashes after the scheme
malformed_mask = df["URL"].str.startswith(("http:////", "https:////"))
print("Malformed URLs found:", malformed_mask.sum())

df.loc[malformed_mask, "URL"] = (
    df.loc[malformed_mask, "URL"]
    .str.replace("http:////", "http://", regex=False)
    .str.replace("https:////", "https://", regex=False)
)

# Verify hostname extraction
hostnames = df["URL"].apply(lambda url: urlsplit(url).hostname)

print("Missing hostnames after correction:", hostnames.isna().sum())

if hostnames.isna().any():
    raise ValueError("Some URLs still have missing hostnames.")

df.to_csv(output_file, index=False)

print("\nCLEANED DATASET CREATED")
print("Dataset shape:", df.shape)
print("Saved to:", output_file)
