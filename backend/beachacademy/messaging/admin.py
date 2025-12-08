from django.contrib import admin
from .models import Conversation, Message, MessageRead

@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ['id', 'created_at', 'updated_at']
    filter_horizontal = ['participants']

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['sender', 'conversation', 'created_at']
    search_fields = ['sender__first_name', 'content']
    readonly_fields = ['created_at']

@admin.register(MessageRead)
class MessageReadAdmin(admin.ModelAdmin):
    list_display = ['reader', 'message', 'read_at']
    search_fields = ['reader__first_name']
