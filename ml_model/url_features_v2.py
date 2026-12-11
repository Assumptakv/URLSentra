import ipaddress
from urllib.parse import urlsplit


FEATURE_NAMES = [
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
    "is_https",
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


def extract_url_features(url):
    raw_url = str(url).strip()

    if "://" not in raw_url:
        raw_url = "http://" + raw_url

    parsed = urlsplit(raw_url)

    scheme = parsed.scheme.lower()
    hostname = (parsed.hostname or "").lower()
    path = parsed.path or ""
    query = parsed.query or ""

    # Treat an empty root path and "/" as equivalent
    if path == "/":
        path = ""

    # Normalize the URL for consistent character counting
    normalized_url = raw_url.lower()

    if normalized_url.endswith("/") and path == "":
        normalized_url = normalized_url[:-1]

    hostname_parts = hostname.split(".") if hostname else []

    try:
        ipaddress.ip_address(hostname.strip("[]"))
        has_ip_address = 1
    except ValueError:
        has_ip_address = 0

    try:
        has_port = int(parsed.port is not None)
    except ValueError:
        has_port = 0

    digit_count = sum(character.isdigit() for character in normalized_url)

    suspicious_keyword_count = sum(
        keyword in normalized_url for keyword in SUSPICIOUS_KEYWORDS
    )

    features = {
        "url_length": len(normalized_url),
        "hostname_length": len(hostname),
        "path_length": len(path),
        "query_length": len(query),
        "count_dots": normalized_url.count("."),
        "count_hyphens": normalized_url.count("-"),
        "count_at": normalized_url.count("@"),
        "count_question": normalized_url.count("?"),
        "count_equal": normalized_url.count("="),
        "count_underscore": normalized_url.count("_"),
        "count_percent": normalized_url.count("%"),
        "count_slash": normalized_url.count("/"),
        "count_digits": digit_count,
        "digit_ratio": digit_count / max(len(normalized_url), 1),
        "count_subdomains": max(len(hostname_parts) - 2, 0),
        "is_https": int(scheme == "https"),
        "has_ip_address": has_ip_address,
        "has_port": has_port,
        "has_fragment": int(bool(parsed.fragment)),
        "suspicious_keyword_count": suspicious_keyword_count,
    }

    return features
