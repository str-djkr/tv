from django.urls import path
from .views import player_view

urlpatterns = [
    path("l/", lambda r: player_view(r, -90)),
    path("r/", lambda r: player_view(r, 90)),
]
