from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Experience, Education
from .serializers import ExperienceSerializer, EducationSerializer


class ExperienceListView(generics.ListAPIView):
    """List all work experiences."""
    
    serializer_class = ExperienceSerializer
    queryset = Experience.objects.filter(is_visible=True)


class EducationListView(generics.ListAPIView):
    """List all education entries."""
    
    serializer_class = EducationSerializer
    queryset = Education.objects.all()


class TimelineView(APIView):
    """Get combined experience and education timeline."""
    
    def get(self, request):
        experiences = ExperienceSerializer(Experience.objects.filter(is_visible=True), many=True).data
        education = EducationSerializer(Education.objects.all(), many=True).data
        
        return Response({
            'experiences': experiences,
            'education': education
        })
