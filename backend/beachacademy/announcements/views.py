from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Announcement, AnnouncementRead
from .serializers import AnnouncementSerializer

class AnnouncementViewSet(viewsets.ModelViewSet):
    queryset = Announcement.objects.filter(is_active=True)
    serializer_class = AnnouncementSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['priority', 'target_audience']
    search_fields = ['title', 'content']
    ordering_fields = ['published_at', 'priority']
    ordering = ['-published_at']

    def check_permissions(self, request):
        if request.method in ['POST', 'PUT', 'PATCH', 'DELETE'] and request.user.role not in ['admin', 'teacher']:
            self.permission_denied(request)
        super().check_permissions(request)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    @action(detail=True, methods=['post'])
    def mark_as_read(self, request, pk=None):
        """Mark announcement as read by current user"""
        announcement = self.get_object()
        read, created = AnnouncementRead.objects.get_or_create(
            announcement=announcement,
            reader=request.user
        )
        if created:
            return Response({'message': 'Announcement marked as read'})
        return Response({'message': 'Already marked as read'})

    @action(detail=False, methods=['get'])
    def unread(self, request):
        """Get unread announcements for current user"""
        unread_announcements = Announcement.objects.filter(
            is_active=True
        ).exclude(read_by__reader=request.user)
        
        serializer = self.get_serializer(unread_announcements, many=True, context={'request': request})
        return Response({
            'unread_count': unread_announcements.count(),
            'announcements': serializer.data
        })

    @action(detail=False, methods=['get'])
    def important(self, request):
        """Get high priority announcements"""
        announcements = Announcement.objects.filter(
            is_active=True,
            priority__in=['high', 'urgent']
        )
        serializer = self.get_serializer(announcements, many=True, context={'request': request})
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def for_audience(self, request):
        """Get announcements for user's role"""
        role_map = {
            'student': 'students',
            'teacher': 'teachers',
            'parent': 'parents',
            'admin': 'all'
        }
        
        audience = role_map.get(request.user.role, 'all')
        announcements = Announcement.objects.filter(
            is_active=True,
            target_audience__in=[audience, 'all']
        )
        
        serializer = self.get_serializer(announcements, many=True, context={'request': request})
        return Response(serializer.data)
