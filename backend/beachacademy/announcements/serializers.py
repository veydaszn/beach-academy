from rest_framework import serializers
from .models import Announcement, AnnouncementRead

class AnnouncementReadSerializer(serializers.ModelSerializer):
    reader_name = serializers.CharField(source='reader.get_full_name', read_only=True)

    class Meta:
        model = AnnouncementRead
        fields = ['id', 'reader', 'reader_name', 'read_at']

class AnnouncementSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.get_full_name', read_only=True)
    read_by_count = serializers.SerializerMethodField()
    is_read = serializers.SerializerMethodField()

    class Meta:
        model = Announcement
        fields = ['id', 'title', 'content', 'author', 'author_name', 'priority',
                  'target_audience', 'published_at', 'updated_at', 'expires_at',
                  'is_active', 'read_by_count', 'is_read']
        read_only_fields = ['id', 'author', 'published_at', 'updated_at']

    def get_read_by_count(self, obj):
        return obj.read_by.count()

    def get_is_read(self, obj):
        request = self.context.get('request')
        if request and request.user:
            return obj.read_by.filter(reader=request.user).exists()
        return False
