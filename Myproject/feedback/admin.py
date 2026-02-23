from django.contrib import admin
from .models import Feedback


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('user', 'rating', 'short_review', 'is_public', 'has_reply', 'created_at')
    list_filter = ('is_public', 'rating', 'created_at')
    search_fields = ('user__username', 'review', 'admin_reply')
    list_editable = ('is_public',)
    readonly_fields = ('user', 'rating', 'review', 'created_at')
    fields = ('user', 'rating', 'review', 'created_at', 'admin_reply', 'is_public')

    def short_review(self, obj):
        return obj.review[:60] + '...' if len(obj.review) > 60 else obj.review
    short_review.short_description = 'Review'

    def has_reply(self, obj):
        return bool(obj.admin_reply)
    has_reply.boolean = True
    has_reply.short_description = 'Replied'