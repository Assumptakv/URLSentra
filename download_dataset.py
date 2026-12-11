from ucimlrepo import fetch_ucirepo
import pandas as pd
from pathlib import Path

print("Downloading PhiUSIIL dataset from UCI...")

dataset = fetch_ucirepo(id=967)

features = dataset.data.features.copy()
targets = dataset.data.targets.copy()

# Give the target column a consistent name.
targets.columns = ["label"]

# Combine features and target.
data = pd.concat([features, targets], axis=1)

# Save the original dataset.
output = Path("data/raw/PhiUSIIL_Phishing_URL_Dataset.csv")
data.to_csv(output, index=False)

print("\nDataset downloaded successfully!")
print("Saved to:", output)
print("Dataset shape:", data.shape)

print("\nColumn names:")
print(data.columns.tolist())

print("\nLabel counts:")
print(data["label"].value_counts(dropna=False))

print("\nFirst five rows:")
print(data.head())
