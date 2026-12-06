from rest_framework import serializers
from .models import SkillCategory, Skill


class SkillSerializer(serializers.ModelSerializer):
    """Serializer for Skill model."""
    
    proficiency_label = serializers.CharField(source='get_proficiency_display', read_only=True)
    
    class Meta:
        model = Skill
        fields = ['id', 'name', 'proficiency', 'proficiency_label', 'icon', 'order']


class SkillCategorySerializer(serializers.ModelSerializer):
    """Serializer for SkillCategory with nested skills."""
    
    skills = serializers.SerializerMethodField()
    
    class Meta:
        model = SkillCategory
        fields = ['id', 'name', 'order', 'skills']
    
    def get_skills(self, obj):
        """Return only visible skills."""
        visible_skills = obj.skills.filter(is_visible=True)
        return SkillSerializer(visible_skills, many=True).data
