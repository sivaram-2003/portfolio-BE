from rest_framework import serializers
from .models import Profile


class ActiveRoleSerializer(serializers.Serializer):
    """Lightweight serializer for active role in profile."""
    id = serializers.IntegerField()
    slug = serializers.CharField()
    name = serializers.CharField()
    title = serializers.CharField()
    theme_color = serializers.CharField()


class ProfileSerializer(serializers.ModelSerializer):
    """Serializer for Profile model."""
    
    active_role_detail = serializers.SerializerMethodField()
    
    class Meta:
        model = Profile
        fields = [
            'id', 'full_name', 'title', 'bio', 'email', 'phone', 'location',
            'avatar', 'resume', 'github_url', 'linkedin_url', 'twitter_url',
            'website_url', 'active_role', 'active_role_detail', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_active_role_detail(self, obj):
        """Return active role details if set."""
        if obj.active_role:
            return ActiveRoleSerializer(obj.active_role).data
        return None
