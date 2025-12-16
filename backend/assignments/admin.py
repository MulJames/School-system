from django.contrib import admin
from .models import Assignment, Submission

class SubmissionInline(admin.TabularInline):
    model = Submission
    extra = 0
    fields = ('student', 'submitted_at', 'grade', 'feedback')
    readonly_fields = ('submitted_at',)
    raw_id_fields = ('student',)

@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'due_date', 'max_points', 'submission_count', 'is_past_due', 'created_at')
    list_filter = ('due_date', 'created_at', 'course')
    search_fields = ('title', 'description', 'course__title')
    raw_id_fields = ('course',)
    readonly_fields = ('created_at', 'updated_at')
    date_hierarchy = 'due_date'
    inlines = [SubmissionInline]
    
    def submission_count(self, obj):
        return obj.submissions.count()
    submission_count.short_description = 'Soumissions'
    
    def is_past_due(self, obj):
        return obj.is_past_due
    is_past_due.boolean = True
    is_past_due.short_description = 'En retard'

@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ('assignment', 'student', 'submitted_at', 'grade', 'is_graded')
    list_filter = ('submitted_at', 'assignment__course')
    search_fields = ('assignment__title', 'student__username', 'student__first_name', 'student__last_name', 'feedback')
    raw_id_fields = ('assignment', 'student')
    readonly_fields = ('submitted_at',)
    date_hierarchy = 'submitted_at'
    
    def is_graded(self, obj):
        return obj.grade is not None
    is_graded.boolean = True
    is_graded.short_description = 'Noté'