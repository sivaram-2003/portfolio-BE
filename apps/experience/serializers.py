from rest_framework import serializers
from .models import Experience, Education


class ExperienceSerializer(serializers.ModelSerializer):
    """Serializer for Experience model."""
    
    class Meta:
        model = Experience
        fields = [
            'id', 'company', 'role', 'location', 'start_date', 'end_date',
            'is_current', 'description', 'technologies', 'technologies_list', 'order'
        ]


class EducationSerializer(serializers.ModelSerializer):
    """Serializer for Education model."""
    
    class Meta:
        model = Education
        fields = [
            'id', 'institution', 'degree', 'field_of_study', 
            'start_date', 'end_date', 'description', 'order'
        ]
