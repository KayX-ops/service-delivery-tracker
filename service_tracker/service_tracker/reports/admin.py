"""
reports/admin.py
Admin panel for managing reports and adding status updates.
HCI Principle – Feedback: admins can add notes to updates, which
are then visible to users in the tracking timeline.
"""

from django.contrib import admin
from .models import Report, StatusUpdate


class StatusUpdateInline(admin.TabularInline):
    model = StatusUpdate
    extra = 1
    fields = ['new_status', 'note', 'timestamp']
    readonly_fields = ['timestamp']


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ['reference_number', 'category', 'status', 'location_text', 'created_at']
    list_filter = ['status', 'category']
    search_fields = ['reference_number', 'description', 'location_text']
    readonly_fields = ['reference_number', 'created_at', 'updated_at']
    inlines = [StatusUpdateInline]

    def save_model(self, request, obj, form, change):
        if change:
            old = Report.objects.get(pk=obj.pk)
            if old.status != obj.status:
                # Auto-log status change when admin updates a report
                StatusUpdate.objects.create(
                    report=obj,
                    old_status=old.status,
                    new_status=obj.status,
                    note=f'Status updated by administrator.'
                )
        super().save_model(request, obj, form, change)


@admin.register(StatusUpdate)
class StatusUpdateAdmin(admin.ModelAdmin):
    list_display = ['report', 'old_status', 'new_status', 'timestamp']
    list_filter = ['new_status']
