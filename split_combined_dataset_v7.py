import pandas as pd
import numpy as np
import ipaddress
import tldextract

from pathlib import Path
from urllib.parse import urlsplit
from sklearn.model_selection import StratifiedGroupKFold

base = Path("data/processed")

urls_file = base / "normalized_combined_url_dataset_v5_cleaned.csv"
features_file = base / "combined_url_features_v5_cleaned.csv"

urls = pd.read_csv(urls_file)
features = pd.read_csv(features_file)

if len(urls) != len(features):
    raise ValueError("URL and feature row counts differ.")

for column in ["label", "source"]:
    if not urls[column].equals(features[column]):
        raise ValueError(f"{column} alignment failed.")

extractor = tldextract.TLDExtract(
    suffix_list_urls=(),
    include_psl_private_domains=True
)

def get_registered_domain(url):
    value = str(url).strip()

    if "://" not in value:
        value = "http://" + value

    hostname = (urlsplit(value).hostname or "").lower().rstrip(".")

    if not hostname:
        raise ValueError(f"Invalid URL: {url}")

    try:
        ipaddress.ip_address(hostname)
        return "IP:" + hostname
    except ValueError:
        pass

    result = extractor(hostname)
    domain = result.top_domain_under_public_suffix

    return domain.lower() if domain else "HOST:" + hostname

domains = urls["URL"].apply(get_registered_domain)

strata = (
    urls["label"].astype(str)
    + "_"
    + urls["source"].astype(str)
)

all_indices = np.arange(len(urls))

print("=" * 70)
print("URLSENTRA V7 DATASET CREATION")
print("=" * 70)

print("Total records:", len(urls))
print("Unique registered domains:", domains.nunique())

first_splitter = StratifiedGroupKFold(
    n_splits=10,
    shuffle=True,
    random_state=42
)

trainval_local, test_local = next(
    first_splitter.split(
        urls[["label"]],
        strata,
        groups=domains
    )
)

trainval_indices = all_indices[trainval_local]
test_indices = all_indices[test_local]

second_splitter = StratifiedGroupKFold(
    n_splits=9,
    shuffle=True,
    random_state=43
)

train_local, validation_local = next(
    second_splitter.split(
        urls.iloc[trainval_indices][["label"]],
        strata.iloc[trainval_indices],
        groups=domains.iloc[trainval_indices]
    )
)

train_indices = trainval_indices[train_local]
validation_indices = trainval_indices[validation_local]

splits = {
    "train": train_indices,
    "validation": validation_indices,
    "test": test_indices
}

# Prevent accidental replacement of existing V7 files.
output_files = {
    "train": "combined_train_v7_registered_domain_grouped.csv",
    "validation": "combined_validation_v7_registered_domain_grouped.csv",
    "test": "combined_test_v7_registered_domain_grouped.csv",
    "manifest": "combined_v7_registered_domain_manifest.csv"
}

for filename in output_files.values():
    if (base / filename).exists():
        raise FileExistsError(
            f"{filename} already exists. Nothing was overwritten."
        )

# Verify complete record partition.
combined_indices = np.concatenate(list(splits.values()))

if not np.array_equal(np.sort(combined_indices), all_indices):
    raise ValueError("Missing or duplicated records.")

# Verify registered-domain separation.
domain_sets = {
    name: set(domains.iloc[indices])
    for name, indices in splits.items()
}

pairs = [
    ("train", "validation"),
    ("train", "test"),
    ("validation", "test")
]

for first, second in pairs:
    overlap = domain_sets[first] & domain_sets[second]

    print(f"{first} vs {second}: {len(overlap)} shared domains")

    if overlap:
        raise ValueError("Registered-domain leakage detected.")

# Verify hostname separation.
def get_hostname(url):
    value = str(url).strip()

    if "://" not in value:
        value = "http://" + value

    return (urlsplit(value).hostname or "").lower().rstrip(".")

hostnames = urls["URL"].apply(get_hostname)

hostname_sets = {
    name: set(hostnames.iloc[indices])
    for name, indices in splits.items()
}

for first, second in pairs:
    overlap = hostname_sets[first] & hostname_sets[second]

    print(f"{first} vs {second}: {len(overlap)} shared hostnames")

    if overlap:
        raise ValueError("Hostname leakage detected.")

# Save feature datasets and manifest.
assignment = np.empty(len(urls), dtype=object)

for name, indices in splits.items():

    part = features.iloc[indices].copy()
    assignment[indices] = name

    output_path = base / output_files[name]
    part.to_csv(output_path, index=False)

    print("\n" + "=" * 60)
    print(name.upper())
    print("=" * 60)
    print("Records:", len(part))
    print("Unique registered domains:", len(domain_sets[name]))
    print("Label distribution:")
    print(part["label"].value_counts().sort_index())
    print("Source distribution:")
    print(part["source"].value_counts())
    print("Saved:", output_path)

manifest = urls[["URL", "label", "source"]].copy()
manifest["registered_domain"] = domains
manifest["split"] = assignment

manifest_path = base / output_files["manifest"]
manifest.to_csv(manifest_path, index=False)

print("\n" + "=" * 70)
print("V7 DATASET CREATION COMPLETED")
print("=" * 70)
print("Total records:", len(combined_indices))
print("Registered-domain separation: PASSED")
print("Hostname separation: PASSED")
print("All records accounted for: PASSED")
print("Manifest saved:", manifest_path)
print("\nV6 datasets and models were not modified.")

