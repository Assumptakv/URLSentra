import pandas as pd
from pathlib import Path
from urllib.parse import urlsplit
from sklearn.model_selection import StratifiedGroupKFold

features_file = Path("data/processed/combined_url_features_v2.csv")
urls_file = Path("data/processed/cleaned_combined_url_dataset.csv")

print("Loading feature dataset...")
df = pd.read_csv(features_file)

print("Loading cleaned URLs for hostname grouping...")
urls_df = pd.read_csv(urls_file)

if len(df) != len(urls_df):
    raise ValueError("Feature and URL datasets have different row counts.")

if not df["label"].equals(urls_df["label"]):
    raise ValueError("Labels do not match between datasets.")

if not df["source"].equals(urls_df["source"]):
    raise ValueError("Source information does not match.")

def get_hostname(url):
    value = str(url).strip()

    if "://" not in value:
        value = "http://" + value

    hostname = urlsplit(value).hostname or ""
    hostname = hostname.lower()

    if hostname.startswith("www."):
        hostname = hostname[4:]

    return hostname

groups = urls_df["URL"].apply(get_hostname)

if (groups == "").any():
    raise ValueError("Some URLs have empty hostnames.")

# Stratify by both label and dataset source.
stratify_key = (
    df["label"].astype(str) + "_" + df["source"].astype(str)
)

# Exclude metadata from the model input.
X = df.drop(columns=["label", "source"])

# Preserve the actual classification labels.
y = df["label"]

splitter = StratifiedGroupKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

print("Creating hostname-grouped training and testing split...")

train_indices, test_indices = next(
    splitter.split(X, stratify_key, groups=groups)
)

train_df = df.iloc[train_indices].copy()
test_df = df.iloc[test_indices].copy()

train_groups = set(groups.iloc[train_indices])
test_groups = set(groups.iloc[test_indices])

overlap = train_groups.intersection(test_groups)

if overlap:
    raise ValueError("Hostname leakage detected.")

train_file = Path("data/processed/combined_train_v2.csv")
test_file = Path("data/processed/combined_test_v2.csv")

train_df.to_csv(train_file, index=False)
test_df.to_csv(test_file, index=False)

print("\n--- NEW DATASET SPLIT RESULTS ---")
print("Total records:", len(df))
print("Training records:", len(train_df))
print("Testing records:", len(test_df))

print("\nTraining percentage:", round(len(train_df) / len(df) * 100, 2))
print("Testing percentage:", round(len(test_df) / len(df) * 100, 2))

print("\nTraining label distribution:")
print(train_df["label"].value_counts().sort_index())

print("\nTesting label distribution:")
print(test_df["label"].value_counts().sort_index())

print("\nTraining source and label distribution:")
print(pd.crosstab(train_df["source"], train_df["label"]))

print("\nTesting source and label distribution:")
print(pd.crosstab(test_df["source"], test_df["label"]))

print("\nUnique training hostnames:", len(train_groups))
print("Unique testing hostnames:", len(test_groups))
print("Hostnames appearing in both sets:", len(overlap))

print("\nSaved training data to:", train_file)
print("Saved testing data to:", test_file)

print("\nDataset splitting completed successfully.")
