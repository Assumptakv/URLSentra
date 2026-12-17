import logging

from rest_framework.decorators import (
    api_view,
    permission_classes,
    authentication_classes
)
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from accounts.authentication import SupabaseAuthentication
from .serializers import URLCheckSerializer
from .services.prediction_v7 import predict_url_v7
from .services.history import save_url_check

logger = logging.getLogger(__name__)


@api_view(["POST"])
@authentication_classes([SupabaseAuthentication])
@permission_classes([IsAuthenticated])
def check_url(request):
    serializer = URLCheckSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    url = serializer.validated_data["url"]

    try:
        result = predict_url_v7(url)

        # Save the analysis to Supabase
        saved_record = save_url_check(request.user.id, result)

        return Response(
            {
                "message": "URL analysis completed successfully.",
                "url": result["url"],
                "prediction": result["prediction"],
                "label": result["label"],
                "phishing_probability": result["phishing_probability"],
                "threshold": result["threshold"],
                "model_version": result["model_version"],
                "history_id": saved_record["id"]
            },
            status=status.HTTP_200_OK
        )

    except Exception:
        logger.exception("URL analysis or history saving failed")

        return Response(
            {
                "message": "An error occurred while analyzing the URL or saving its history."
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
