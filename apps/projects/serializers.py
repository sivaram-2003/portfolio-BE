from rest_framework import serializers
from .models import Project, ProjectImage


class ProjectImageSerializer(serializers.ModelSerializer):
    """Serializer for ProjectImage model."""
    
    class Meta:
        model = ProjectImage
        fields = ['id', 'image', 'caption', 'order']


class ProjectListSerializer(serializers.ModelSerializer):
    """Serializer for Project list view."""
    
    tech_stack_list = serializers.ReadOnlyField()
    
    class Meta:
        model = Project
        fields = [
            'id', 'title', 'slug', 'short_description', 'thumbnail',
            'tech_stack_list', 'live_url', 'github_url', 'status',
            'is_featured', 'created_at'
        ]


class ProjectDetailSerializer(serializers.ModelSerializer):
    """Serializer for Project detail view."""
    
    tech_stack_list = serializers.ReadOnlyField()
    images = ProjectImageSerializer(many=True, read_only=True)
    
    class Meta:
        model = Project
        fields = [
            'id', 'title', 'slug', 'short_description', 'description',
            'thumbnail', 'images', 'tech_stack_list', 'live_url', 
            'github_url', 'status', 'is_featured', 'created_at', 'updated_at'
        ]
