from django.contrib import admin

from .models import Feedback


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('user', 'category', 'created_at', 'message_preview')
    list_filter = ('category', 'created_at')
    search_fields = ('user__username', 'user__email', 'message')
    readonly_fields = ('created_at', 'updated_at')
    date_hierarchy = 'created_at'

    def message_preview(self, obj):
        return obj.message[:100] + '...' if len(obj.message) > 100 else obj.message
    message_preview.short_description = 'Message Preview'
