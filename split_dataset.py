import pandas as pd
from urllib.parse import urlsplit
from pathlib import Path
from sklearn.model_selection import StratifiedGroupKFold

features_file = Path("data/processed/url_features.csv")
urls_file = Path("data/processed/url_dataset.csv")

print("Loading feature dataset...")
df = pd.read_csv(features_file)

print("Loading original URLs for hostname grouping...")
urls_df = pd.read_csv(urls_file)

if len(df) != len(urls_df):
    raise ValueError("The feature dataset and URL dataset have different row counts.")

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
    raise ValueError("Some URLs have an empty hostname.")

X = df.drop(columns=["label"])
y = df["label"]

# Five folds provide approximately 80% training and 20% testing.
splitter = StratifiedGroupKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

train_indices, test_indices = next(
    splitter.split(X, y, groups=groups)
)

train_df = df.iloc[train_indices].copy()
test_df = df.iloc[test_indices].copy()

train_groups = set(groups.iloc[train_indices])
test_groups = set(groups.iloc[test_indices])

overlap = train_groups.intersection(test_groups)

if overlap:
    raise ValueError("Hostname leakage detected between training and testing sets.")

train_file = Path("data/processed/train_dataset.csv")
test_file = Path("data/processed/test_dataset.csv")

train_df.to_csv(train_file, index=False)
test_df.to_csv(test_file, index=False)

print("\n--- DATASET SPLIT RESULTS ---")
print("Total records:", len(df))
print("Training records:", len(train_df))
print("Testing records:", len(test_df))

print("\nTraining percentage:", round(len(train_df) / len(df) * 100, 2), "%")
print("Testing percentage:", round(len(test_df) / len(df) * 100, 2), "%")

print("\nTraining label distribution:")
print(train_df["label"].value_counts().sort_index())

print("\nTesting label distribution:")
print(test_df["label"].value_counts().sort_index())

print("\nUnique training hostnames:", len(train_groups))
print("Unique testing hostnames:", len(test_groups))
print("Hostnames appearing in both sets:", len(overlap))

print("\nSaved training data to:", train_file)
print("Saved testing data to:", test_file)
print("\nDataset splitting completed successfully.")
