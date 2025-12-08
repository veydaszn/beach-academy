from django.contrib import admin
from .models import Announcement, AnnouncementRead

@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'priority', 'target_audience', 'is_active', 'published_at']
    list_filter = ['is_active', 'priority', 'target_audience', 'published_at']
    search_fields = ['title', 'content']
    readonly_fields = ['published_at', 'updated_at']

@admin.register(AnnouncementRead)
class AnnouncementReadAdmin(admin.ModelAdmin):
    list_display = ['announcement', 'reader', 'read_at']
    search_fields = ['announcement__title', 'reader__first_name']
