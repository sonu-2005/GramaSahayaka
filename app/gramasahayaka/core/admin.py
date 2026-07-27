from django.contrib import admin

from .models import HelpRequest


@admin.register(HelpRequest)
class HelpRequestAdmin(admin.ModelAdmin):
    list_display = ('tracking_id', 'name', 'category', 'urgency', 'status', 'location', 'submitted_at')
    list_filter = ('category', 'urgency', 'status', 'submitted_at')
    search_fields = ('tracking_id', 'name', 'phone', 'description', 'location')
    readonly_fields = ('tracking_id', 'submitted_at', 'updated_at')
    list_editable = ('status', 'urgency')
    ordering = ('-submitted_at',)
