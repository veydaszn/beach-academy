from django.contrib import admin
from .models import Parent

@admin.register(Parent)
class ParentAdmin(admin.ModelAdmin):
    list_display = ['user', 'relationship', 'is_active', 'created_at']
    list_filter = ['is_active', 'relationship']
    search_fields = ['user__first_name', 'user__last_name', 'user__email']
