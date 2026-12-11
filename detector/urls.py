from django.urls import path
from .views import check_url

urlpatterns = [
    path("check/", check_url, name="check_url"),
]
