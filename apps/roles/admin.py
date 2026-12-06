from django.contrib import admin
from django.utils.html import format_html
from .models import Role, RoleSkill, RoleProject, RoleExperience, Certification


class RoleSkillInline(admin.TabularInline):
    """Inline for managing skills within a role."""
    model = RoleSkill
    extra = 1
    autocomplete_fields = ['skill']
    fields = ['skill', 'is_primary', 'is_visible', 'display_order', 'proficiency_override']
    ordering = ['display_order']


class RoleProjectInline(admin.TabularInline):
    """Inline for managing projects within a role."""
    model = RoleProject
    extra = 1
    autocomplete_fields = ['project']
    fields = ['project', 'is_featured', 'is_visible', 'display_order', 'contribution_note']
    ordering = ['-is_featured', 'display_order']


class RoleExperienceInline(admin.TabularInline):
    """Inline for managing experiences within a role."""
    model = RoleExperience
    extra = 1
    autocomplete_fields = ['experience']
    fields = ['experience', 'is_visible', 'display_order', 'relevance_note']
    ordering = ['display_order']


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    """Admin configuration for Role model."""
    
    list_display = [
        'name', 'slug', 'theme_color_preview', 'is_active', 
        'is_default', 'experience_display', 'skill_count', 
        'project_count', 'display_order'
    ]
    list_filter = ['is_active', 'is_default']
    list_editable = ['is_active', 'is_default', 'display_order']
    search_fields = ['name', 'slug', 'title', 'description']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['created_at', 'updated_at', 'experience_years', 'experience_display']
    
    inlines = [RoleSkillInline, RoleProjectInline, RoleExperienceInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'title', 'tagline', 'description')
        }),
        ('Theming', {
            'fields': ('theme_color', 'icon'),
            'classes': ('collapse',)
        }),
        ('Display Settings', {
            'fields': ('is_active', 'is_default', 'display_order')
        }),
        ('Role-Specific Overrides', {
            'fields': ('bio_override', 'resume'),
            'classes': ('collapse',)
        }),
        ('Experience Tracking', {
            'fields': ('experience_start_date', 'experience_years', 'experience_display'),
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def theme_color_preview(self, obj):
        return format_html(
            '<div style="width: 30px; height: 30px; background-color: {}; '
            'border-radius: 4px; border: 1px solid #ccc;"></div>',
            obj.theme_color
        )
    theme_color_preview.short_description = 'Color'
    
    def skill_count(self, obj):
        return obj.role_skills.filter(is_visible=True).count()
    skill_count.short_description = 'Skills'
    
    def project_count(self, obj):
        return obj.role_projects.filter(is_visible=True).count()
    project_count.short_description = 'Projects'


@admin.register(RoleSkill)
class RoleSkillAdmin(admin.ModelAdmin):
    """Admin for RoleSkill - useful for bulk management."""
    
    list_display = ['role', 'skill', 'is_primary', 'is_visible', 'effective_proficiency', 'display_order']
    list_filter = ['role', 'is_primary', 'is_visible']
    list_editable = ['is_primary', 'is_visible', 'display_order']
    search_fields = ['skill__name', 'role__name']
    autocomplete_fields = ['role', 'skill']


@admin.register(RoleProject)
class RoleProjectAdmin(admin.ModelAdmin):
    """Admin for RoleProject - useful for bulk management."""
    
    list_display = ['role', 'project', 'is_featured', 'is_visible', 'display_order']
    list_filter = ['role', 'is_featured', 'is_visible']
    list_editable = ['is_featured', 'is_visible', 'display_order']
    search_fields = ['project__title', 'role__name']
    autocomplete_fields = ['role', 'project']


@admin.register(RoleExperience)
class RoleExperienceAdmin(admin.ModelAdmin):
    """Admin for RoleExperience - useful for bulk management."""
    
    list_display = ['role', 'experience', 'is_visible', 'display_order']
    list_filter = ['role', 'is_visible']
    list_editable = ['is_visible', 'display_order']
    search_fields = ['experience__company', 'role__name']
    autocomplete_fields = ['role', 'experience']


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    """Admin configuration for Certification model."""
    
    list_display = ['name', 'issuer', 'issue_date', 'is_valid', 'is_visible', 'display_order']
    list_filter = ['issuer', 'is_visible', 'roles']
    list_editable = ['is_visible', 'display_order']
    search_fields = ['name', 'issuer', 'credential_id']
    filter_horizontal = ['roles']
    readonly_fields = ['is_valid']
    
    fieldsets = (
        ('Certification Details', {
            'fields': ('name', 'issuer', 'credential_id', 'credential_url')
        }),
        ('Dates', {
            'fields': ('issue_date', 'expiry_date', 'is_valid')
        }),
        ('Media', {
            'fields': ('image',)
        }),
        ('Role Association', {
            'fields': ('roles',),
            'description': 'Select which professional roles this certification is relevant to.'
        }),
        ('Display Settings', {
            'fields': ('is_visible', 'display_order')
        }),
    )
