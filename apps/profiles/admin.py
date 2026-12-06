from django.contrib import admin
from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    """Admin configuration for Profile model."""
    
    list_display = ['full_name', 'title', 'email', 'updated_at']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('full_name', 'title', 'bio', 'avatar')
        }),
        ('Contact', {
            'fields': ('email', 'phone', 'location')
        }),
        ('Documents', {
            'fields': ('resume',)
        }),
        ('Social Links', {
            'fields': ('github_url', 'linkedin_url', 'twitter_url', 'website_url')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def has_add_permission(self, request):
        # Only allow adding if no profile exists
        return not Profile.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        # Prevent deletion of profile
        return False
