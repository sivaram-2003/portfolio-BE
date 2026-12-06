from django.contrib import admin
from .models import SkillCategory, Skill


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    """Admin configuration for SkillCategory model."""
    
    list_display = ['name', 'order', 'skill_count']
    list_editable = ['order']
    
    def skill_count(self, obj):
        return obj.skills.count()
    skill_count.short_description = 'Skills'


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    """Admin configuration for Skill model."""
    
    list_display = ['name', 'category', 'proficiency', 'is_visible', 'icon', 'order']
    list_filter = ['category', 'proficiency', 'is_visible']
    list_editable = ['proficiency', 'is_visible', 'order']
    search_fields = ['name']
