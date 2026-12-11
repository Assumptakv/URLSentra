from rest_framework import serializers


class URLCheckSerializer(serializers.Serializer):
    url = serializers.URLField(
        required=True,
        allow_blank=False,
        max_length=2048
    )

    def validate_url(self, value):
        if not value.lower().startswith(("http://", "https://")):
            raise serializers.ValidationError(
                "Only HTTP and HTTPS URLs are supported."
            )

        return value
