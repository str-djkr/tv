# player/views.py
from django.shortcuts import render
from .models import Video

def player_view(request, rotation):
    video = Video.objects.filter(is_active=True).first()
    return render(
        request,
        "player/player.html",
        {
            "rotation": rotation,
            "video": video,
        },
    )
