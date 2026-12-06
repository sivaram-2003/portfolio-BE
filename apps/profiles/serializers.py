from rest_framework import serializers
from .models import Profile


class ProfileSerializer(serializers.ModelSerializer):
    """Serializer for Profile model."""
    
    class Meta:
        model = Profile
        fields = [
            'id', 'full_name', 'title', 'bio', 'email', 'phone', 'location',
            'avatar', 'resume', 'github_url', 'linkedin_url', 'twitter_url',
            'website_url', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
