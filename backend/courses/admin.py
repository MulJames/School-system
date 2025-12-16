from django.contrib import admin
from .models import Course, CourseResource

class CourseResourceInline(admin.TabularInline):
    model = CourseResource
    extra = 1
    fields = ('title', 'resource_type', 'file', 'external_url', 'description')
    readonly_fields = ('created_at',)

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'code', 'teacher', 'start_date', 'end_date', 'student_count', 'created_at')
    list_filter = ('start_date', 'end_date', 'created_at')
    search_fields = ('title', 'code', 'description', 'teacher__username', 'teacher__first_name', 'teacher__last_name')
    filter_horizontal = ('students',)
    raw_id_fields = ('teacher',)
    date_hierarchy = 'start_date'
    inlines = [CourseResourceInline]
    
    def student_count(self, obj):
        return obj.students.count()
    student_count.short_description = 'Nombre d\'étudiants'

@admin.register(CourseResource)
class CourseResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'resource_type', 'created_at')
    list_filter = ('resource_type', 'created_at')
    search_fields = ('title', 'course__title', 'description')
    raw_id_fields = ('course',)
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'