from rest_framework import serializers
from .models import Course, CourseResource

class CourseResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseResource
        fields = '__all__'

class CourseSerializer(serializers.ModelSerializer):
    teacher_name = serializers.CharField(source='teacher.get_full_name', read_only=True)
    student_count = serializers.SerializerMethodField()
    resources = CourseResourceSerializer(many=True, read_only=True)
    
    class Meta:
        model = Course
        fields = '__all__'
    
    def get_student_count(self, obj):
        return obj.students.count()