from django.contrib import admin
from .models import Experience, Education


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    """Admin configuration for Experience model."""
    
    list_display = ['role', 'company', 'start_date', 'end_date', 'is_current', 'is_visible', 'order']
    list_filter = ['is_current', 'is_visible']
    list_editable = ['is_visible', 'order']
    search_fields = ['company', 'role']
    
    fieldsets = (
        ('Job Details', {
            'fields': ('company', 'role', 'location')
        }),
        ('Duration', {
            'fields': ('start_date', 'end_date', 'is_current')
        }),
        ('Description', {
            'fields': ('description', 'technologies')
        }),
        ('Display', {
            'fields': ('order',)
        }),
    )


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    """Admin configuration for Education model."""
    
    list_display = ['degree', 'institution', 'field_of_study', 'start_date', 'end_date', 'order']
    list_editable = ['order']
    search_fields = ['institution', 'degree', 'field_of_study']
