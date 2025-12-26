# player/admin.py
from django.contrib import admin
from .models import Video

@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active", "uploaded_at")
    list_editable = ("is_active",)
