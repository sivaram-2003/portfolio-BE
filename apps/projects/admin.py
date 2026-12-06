from django.contrib import admin
from django.utils.html import format_html
from .models import Project, ProjectImage


class ProjectImageInline(admin.TabularInline):
    """Inline admin for project images."""
    model = ProjectImage
    extra = 1
    fields = ['image', 'caption', 'order']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    """Admin configuration for Project model."""
    
    list_display = ['title', 'status', 'is_featured', 'is_visible', 'thumbnail_preview', 'order', 'created_at']
    list_filter = ['status', 'is_featured', 'is_visible', 'created_at']
    list_editable = ['is_featured', 'is_visible', 'order']
    search_fields = ['title', 'description', 'tech_stack']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['created_at', 'updated_at', 'thumbnail_preview_large']
    
    inlines = [ProjectImageInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'short_description', 'description')
        }),
        ('Media', {
            'fields': ('thumbnail', 'thumbnail_preview_large')
        }),
        ('Technical Details', {
            'fields': ('tech_stack',)
        }),
        ('Links', {
            'fields': ('live_url', 'github_url')
        }),
        ('Display Settings', {
            'fields': ('status', 'is_featured', 'order')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def thumbnail_preview(self, obj):
        if obj.thumbnail:
            return format_html(
                '<img src="{}" style="max-height: 50px; max-width: 100px;"/>',
                obj.thumbnail.url
            )
        return "No image"
    thumbnail_preview.short_description = 'Thumbnail'
    
    def thumbnail_preview_large(self, obj):
        if obj.thumbnail:
            return format_html(
                '<img src="{}" style="max-height: 200px;"/>',
                obj.thumbnail.url
            )
        return "No image"
    thumbnail_preview_large.short_description = 'Preview'
