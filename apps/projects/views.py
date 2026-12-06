from rest_framework import generics
from .models import Project
from .serializers import ProjectListSerializer, ProjectDetailSerializer


class ProjectListView(generics.ListAPIView):
    """List all projects."""
    
    serializer_class = ProjectListSerializer
    
    def get_queryset(self):
        queryset = Project.objects.filter(is_visible=True)
        
        # Filter by featured
        featured = self.request.query_params.get('featured')
        if featured and featured.lower() == 'true':
            queryset = queryset.filter(is_featured=True)
        
        # Filter by status
        status = self.request.query_params.get('status')
        if status:
            queryset = queryset.filter(status=status)
        
        return queryset


class ProjectDetailView(generics.RetrieveAPIView):
    """Get a single project by slug."""
    
    serializer_class = ProjectDetailSerializer
    lookup_field = 'slug'
    queryset = Project.objects.filter(is_visible=True)
