from rest_framework import generics
from .models import SkillCategory
from .serializers import SkillCategorySerializer


class SkillListView(generics.ListAPIView):
    """List all skills grouped by category."""
    
    serializer_class = SkillCategorySerializer
    queryset = SkillCategory.objects.prefetch_related('skills').all()
