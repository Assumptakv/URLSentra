from accounts.supabase_client import get_supabase_admin_client


def save_url_check(user_id, result):
    client = get_supabase_admin_client()

    record = {
        "user_id": str(user_id),
        "url": result["url"],
        "prediction": result["prediction"].lower(),
        "model_name": result["model_version"],
        "phishing_probability": result["phishing_probability"],
    }

    response = (
        client
        .table("url_checks")
        .insert(record)
        .execute()
    )

    if not response.data:
        raise RuntimeError("URL analysis history could not be saved.")

    return response.data[0]
