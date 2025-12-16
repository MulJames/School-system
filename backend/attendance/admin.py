from django.contrib import admin
from .models import Attendance

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'date', 'status', 'recorded_by', 'notes_preview')
    list_filter = ('status', 'date', 'course', 'recorded_by')
    search_fields = ('student__username', 'student__first_name', 'student__last_name', 
                    'course__title', 'notes')
    raw_id_fields = ('student', 'course', 'recorded_by')
    date_hierarchy = 'date'
    readonly_fields = ('recorded_by',)
    
    def notes_preview(self, obj):
        return obj.notes[:50] + '...' if obj.notes and len(obj.notes) > 50 else obj.notes
    notes_preview.short_description = 'Notes'
    
    def save_model(self, request, obj, form, change):
        if not obj.recorded_by_id:
            obj.recorded_by = request.user
        super().save_model(request, obj, form, change)