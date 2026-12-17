import ipaddress
from urllib.parse import urlsplit


FEATURE_NAMES_V5 = [
    "url_length",
    "hostname_length",
    "path_length",
    "query_length",
    "count_dots",
    "count_hyphens",
    "count_at",
    "count_question",
    "count_equal",
    "count_underscore",
    "count_percent",
    "count_slash",
    "count_digits",
    "digit_ratio",
    "count_subdomains",
    "has_ip_address",
    "has_port",
    "has_fragment",
    "suspicious_keyword_count",
]

SUSPICIOUS_KEYWORDS = [
    "login",
    "verify",
    "account",
    "update",
    "secure",
    "banking",
    "signin",
    "password",
    "confirm",
    "wallet",
    "paypal",
    "admin",
]


def extract_url_features_v5_compatible(url):
    raw_url = str(url).strip()
    lower_url = raw_url.lower()

    if "://" not in raw_url:
        raw_url = "http://" + raw_url

    parsed = urlsplit(raw_url)

    hostname = parsed.hostname or ""
    path = parsed.path or ""
    query = parsed.query or ""

    hostname_parts = hostname.split(".") if hostname else []

    try:
        ipaddress.ip_address(hostname.strip("[]"))
        has_ip_address = 1
    except ValueError:
        has_ip_address = 0

    try:
        has_port = 1 if parsed.port is not None else 0
    except ValueError:
        has_port = 0

    # Historical V5 root-path handling.
    if path == "/":
        path_length = 0
    else:
        path_length = len(path)

    # Historical V5 trailing-slash handling:
    # Apply only when the parsed path is empty or "/".
    feature_url = raw_url

    if path in ("", "/") and raw_url.endswith("/"):
        feature_url = raw_url[:-1]

    digit_count = sum(character.isdigit() for character in feature_url)

    suspicious_keyword_count = sum(
        keyword in lower_url
        for keyword in SUSPICIOUS_KEYWORDS
    )

    features = {
        "url_length": len(feature_url),
        "hostname_length": len(hostname),
        "path_length": path_length,
        "query_length": len(query),
        "count_dots": raw_url.count("."),
        "count_hyphens": raw_url.count("-"),
        "count_at": raw_url.count("@"),
        "count_question": raw_url.count("?"),
        "count_equal": raw_url.count("="),
        "count_underscore": raw_url.count("_"),
        "count_percent": raw_url.count("%"),
        "count_slash": feature_url.count("/"),
        "count_digits": digit_count,
        "digit_ratio": digit_count / max(len(feature_url), 1),
        "count_subdomains": max(len(hostname_parts) - 2, 0),
        "has_ip_address": has_ip_address,
        "has_port": has_port,
        "has_fragment": int(bool(parsed.fragment)),
        "suspicious_keyword_count": suspicious_keyword_count,
    }

    return features
