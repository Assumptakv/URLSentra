from supabase import create_client, Client
from django.conf import settings


def get_supabase_auth_client() -> Client:
    return create_client(
        settings.SUPABASE_URL,
        settings.SUPABASE_ANON_KEY
    )


def get_supabase_admin_client() -> Client:
    secret_key = settings.SUPABASE_SECRET_KEY

    if not secret_key:
        raise ValueError("SUPABASE_SECRET_KEY is not configured.")

    return create_client(
        settings.SUPABASE_URL,
        secret_key
    )
