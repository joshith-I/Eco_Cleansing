from django.contrib import admin
from django.utils.html import format_html
from .models import PickupRequest

@admin.register(PickupRequest)
class PickupRequestAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'waste_type', 'quantity', 'status_badge', 'scheduled_date', 'created_at']
    list_filter = ['status', 'waste_type', 'created_at', 'scheduled_date']
    search_fields = ['user__username', 'user__email', 'address', 'id']
    readonly_fields = ['created_at', 'updated_at', 'user']
    
    fieldsets = (
        ('Request Information', {
            'fields': ('user', 'waste_type', 'quantity', 'address', 'notes')
        }),
        ('Status Management', {
            'fields': ('status', 'scheduled_date', 'admin_notes'),
            'description': 'Update the status and add scheduling information'
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def status_badge(self, obj):
        colors = {
            'pending': '#ffc107',
            'accepted': '#17a2b8',
            'scheduled': '#007bff',
            'on_the_way': '#fd7e14',
            'completed': '#28a745',
            'cancelled': '#dc3545',
        }
        return format_html(
            '<span style="background-color: {}; color: white; padding: 5px 10px; border-radius: 5px; font-weight: bold;">{}</span>',
            colors.get(obj.status, '#6c757d'),
            obj.get_status_display()
        )
    status_badge.short_description = 'Status'
    
    actions = ['mark_as_accepted', 'mark_as_scheduled', 'mark_as_on_the_way', 'mark_as_completed']
    
    def mark_as_accepted(self, request, queryset):
        updated = queryset.filter(status='pending').update(status='accepted')
        self.message_user(request, f'{updated} request(s) marked as accepted.')
    mark_as_accepted.short_description = "Mark selected as Accepted"
    
    def mark_as_scheduled(self, request, queryset):
        updated = queryset.filter(status='accepted').update(status='scheduled')
        self.message_user(request, f'{updated} request(s) marked as scheduled.')
    mark_as_scheduled.short_description = "Mark selected as Scheduled"
    
    def mark_as_on_the_way(self, request, queryset):
        updated = queryset.filter(status='scheduled').update(status='on_the_way')
        self.message_user(request, f'{updated} request(s) marked as on the way.')
    mark_as_on_the_way.short_description = "Mark selected as On The Way"
    
    def mark_as_completed(self, request, queryset):
        updated = queryset.update(status='completed')
        self.message_user(request, f'{updated} request(s) marked as completed.')
    mark_as_completed.short_description = "Mark selected as Completed"