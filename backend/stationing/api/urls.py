from django.urls import path
from .views import StationOffsetView

urlpatterns = [
    path("station-offset/", StationOffsetView.as_view(), name="station-offset"),
]
