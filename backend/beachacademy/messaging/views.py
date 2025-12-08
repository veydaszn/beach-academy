from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from .models import Conversation, Message, MessageRead
from .serializers import ConversationSerializer, MessageSerializer

class ConversationViewSet(viewsets.ModelViewSet):
    queryset = Conversation.objects.all()
    serializer_class = ConversationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return self.request.user.conversations.all()

    @action(detail=False, methods=['post'])
    def start_conversation(self, request):
        """Start a new conversation with one or more users"""
        participant_ids = request.data.get('participant_ids', [])
        if not participant_ids:
            return Response({'error': 'participant_ids required'}, status=status.HTTP_400_BAD_REQUEST)
        
        from django.contrib.auth import get_user_model
        User = get_user_model()
        
        participants = User.objects.filter(id__in=participant_ids)
        if not participants.exists():
            return Response({'error': 'No participants found'}, status=status.HTTP_404_NOT_FOUND)
        
        conversation, created = Conversation.objects.get_or_create(created_at=None)
        conversation.participants.add(request.user, *participants)
        
        serializer = self.get_serializer(conversation)
        return Response(serializer.data, status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)

    @action(detail=True, methods=['get'])
    def messages(self, request, pk=None):
        """Get all messages in a conversation"""
        conversation = self.get_object()
        messages = conversation.messages.all()
        serializer = MessageSerializer(messages, many=True, context={'request': request})
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def send_message(self, request, pk=None):
        """Send a message in a conversation"""
        conversation = self.get_object()
        content = request.data.get('content')
        if not content:
            return Response({'error': 'content required'}, status=status.HTTP_400_BAD_REQUEST)
        
        message = Message.objects.create(
            conversation=conversation,
            sender=request.user,
            content=content
        )
        serializer = MessageSerializer(message, context={'request': request})
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'])
    def mark_as_read(self, request, pk=None):
        """Mark conversation messages as read"""
        conversation = self.get_object()
        messages = conversation.messages.exclude(sender=request.user)
        
        for message in messages:
            MessageRead.objects.get_or_create(message=message, reader=request.user)
        
        return Response({'message': f'Marked {messages.count()} messages as read'})

    @action(detail=False, methods=['get'])
    def unread_conversations(self, request):
        """Get conversations with unread messages"""
        conversations = request.user.conversations.all()
        unread_convs = []
        
        for conv in conversations:
            unread_count = conv.messages.exclude(read_by__reader=request.user).count()
            if unread_count > 0:
                unread_convs.append({
                    'id': conv.id,
                    'participants': [p.get_full_name() for p in conv.participants.exclude(id=request.user.id)],
                    'unread_count': unread_count
                })
        
        return Response(unread_convs)
