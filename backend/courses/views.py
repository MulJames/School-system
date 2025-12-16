from rest_framework import generics, permissions
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Course, CourseResource
from .serializers import CourseSerializer, CourseResourceSerializer

class CourseListCreateView(generics.ListCreateAPIView):
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'teacher':
            return Course.objects.filter(teacher=user)
        elif user.role == 'student':
            return user.enrolled_courses.all()
        return Course.objects.all()
    
    def perform_create(self, serializer):
        if self.request.user.role == 'teacher':
            serializer.save(teacher=self.request.user)

class CourseDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'teacher':
            return Course.objects.filter(teacher=user)
        elif user.role == 'student':
            return user.enrolled_courses.all()
        return Course.objects.all()

@api_view(['GET'])
def course_resources_view(request, course_id):
    resources = CourseResource.objects.filter(course_id=course_id)
    serializer = CourseResourceSerializer(resources, many=True)
    return Response(serializer.data)