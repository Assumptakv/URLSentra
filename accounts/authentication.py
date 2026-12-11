from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed

from .supabase_client import get_supabase_auth_client


class SupabaseAuthenticatedUser:

    def __init__(self, user):
        self.id = user.id
        self.email = user.email
        self.user = user
        self.is_authenticated = True
        self.is_anonymous = False


class SupabaseAuthentication(BaseAuthentication):

    def authenticate(self, request):
        authorization = request.headers.get("Authorization", "")

        if not authorization:
            return None

        parts = authorization.split()

        if len(parts) != 2 or parts[0].lower() != "bearer":
            raise AuthenticationFailed("Invalid authorization header.")

        token = parts[1]

        try:
            supabase_auth = get_supabase_auth_client()
            result = supabase_auth.auth.get_user(token)

            if result is None or result.user is None:
                raise AuthenticationFailed("Invalid or expired access token.")

            authenticated_user = SupabaseAuthenticatedUser(result.user)

            return (authenticated_user, token)

        except AuthenticationFailed:
            raise

        except Exception:
            raise AuthenticationFailed("Invalid or expired access token.")

    def authenticate_header(self, request):
        return "Bearer"
