from rest_framework import serializers


class RegisterSerializer(serializers.Serializer):
    full_name = serializers.CharField(
        max_length=150,
        required=True
    )

    email = serializers.EmailField(
        required=True
    )

    password = serializers.CharField(
        min_length=8,
        write_only=True,
        required=True
    )

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField(
        required=True
    )

    password = serializers.CharField(
        write_only=True,
        required=True
    )

class ForgotPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField(
        required=True
    )
