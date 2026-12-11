from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status

from .serializers import RegisterSerializer, LoginSerializer, ForgotPasswordSerializer
from .supabase_client import get_supabase_auth_client


@api_view(["POST"])
@permission_classes([AllowAny])
def register_user(request):
    serializer = RegisterSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    full_name = serializer.validated_data["full_name"]
    email = serializer.validated_data["email"]
    password = serializer.validated_data["password"]

    try:
        supabase_auth = get_supabase_auth_client()

        result = supabase_auth.auth.sign_up({
            "email": email,
            "password": password,
            "options": {
                "data": {
                    "full_name": full_name
                }
            }
        })

        if result.user is None:
            return Response(
                {"message": "Registration could not be completed."},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "message": "Registration successful. Check your email for verification."
            },
            status=status.HTTP_201_CREATED
        )

    except Exception:
        return Response(
            {"message": "Registration failed. Please check your details and try again."},
            status=status.HTTP_400_BAD_REQUEST
        )

@api_view(["POST"])
@permission_classes([AllowAny])
def login_user(request):
    serializer = LoginSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    email = serializer.validated_data["email"]
    password = serializer.validated_data["password"]

    try:
        supabase_auth = get_supabase_auth_client()

        result = supabase_auth.auth.sign_in_with_password({
            "email": email,
            "password": password
        })

        if result.session is None:
            return Response(
                {"message": "Login could not be completed. Please check your credentials."},
                status=status.HTTP_401_UNAUTHORIZED
            )

        return Response(
            {
                "message": "Login successful.",
                "access_token": result.session.access_token,
                "refresh_token": result.session.refresh_token,
                "token_type": result.session.token_type,
                "expires_in": result.session.expires_in,
                "user": {
                    "id": result.user.id,
                    "email": result.user.email
                }
            },
            status=status.HTTP_200_OK
        )

    except Exception:
        return Response(
            {"message": "Login failed. Please check your email and password."},
            status=status.HTTP_401_UNAUTHORIZED
        )

@api_view(["POST"])
@permission_classes([AllowAny])
def forgot_password(request):
    serializer = ForgotPasswordSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    email = serializer.validated_data["email"]

    try:
        supabase_auth = get_supabase_auth_client()

        supabase_auth.auth.reset_password_for_email(email, options={"redirect_to": "http://localhost:3000/reset-password"})

        return Response(
            {
                "message": "If an account exists with this email, a password-reset link will be sent."
            },
            status=status.HTTP_200_OK
        )

    except Exception:
        return Response(
            {
                "message": "Unable to process your request. Please try again."
            },
            status=status.HTTP_400_BAD_REQUEST
        )

