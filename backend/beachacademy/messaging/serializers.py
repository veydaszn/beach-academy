from rest_framework import serializers
from .models import Conversation, Message, MessageRead
from accounts.serializers import UserSerializer

class MessageReadSerializer(serializers.ModelSerializer):
    reader_name = serializers.CharField(source='reader.get_full_name', read_only=True)

    class Meta:
        model = MessageRead
        fields = ['id', 'reader', 'reader_name', 'read_at']

class MessageSerializer(serializers.ModelSerializer):
    sender_name = serializers.CharField(source='sender.get_full_name', read_only=True)
    read_by = MessageReadSerializer(many=True, read_only=True)
    is_read = serializers.SerializerMethodField()

    class Meta:
        model = Message
        fields = ['id', 'conversation', 'sender', 'sender_name', 'content', 'read_by', 'is_read', 'created_at']
        read_only_fields = ['id', 'sender', 'created_at']

    def get_is_read(self, obj):
        request = self.context.get('request')
        if request and request.user:
            return obj.read_by.filter(reader=request.user).exists()
        return False

class ConversationSerializer(serializers.ModelSerializer):
    participants = UserSerializer(many=True, read_only=True)
    last_message = serializers.SerializerMethodField()
    unread_count = serializers.SerializerMethodField()

    class Meta:
        model = Conversation
        fields = ['id', 'participants', 'last_message', 'unread_count', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_last_message(self, obj):
        last_message = obj.messages.last()
        if last_message:
            return MessageSerializer(last_message).data
        return None

    def get_unread_count(self, obj):
        request = self.context.get('request')
        if request and request.user:
            unread_messages = obj.messages.exclude(read_by__reader=request.user)
            return unread_messages.count()
        return 0
