from rest_framework import serializers
from .models import Role, RoleSkill, RoleProject, RoleExperience, Certification
from apps.skills.models import Skill, SkillCategory
from apps.projects.models import Project
from apps.experience.models import Experience
from apps.profiles.models import Profile


class RoleListSerializer(serializers.ModelSerializer):
    """Serializer for listing roles in the role switcher."""
    experience_display = serializers.ReadOnlyField()
    
    class Meta:
        model = Role
        fields = [
            'id', 'slug', 'name', 'title', 'tagline', 'icon',
            'theme_color', 'is_default', 'display_order', 'experience_display'
        ]


class RoleDetailSerializer(serializers.ModelSerializer):
    """Serializer for role details."""
    experience_display = serializers.ReadOnlyField()
    experience_years = serializers.ReadOnlyField()
    
    class Meta:
        model = Role
        fields = [
            'id', 'slug', 'name', 'title', 'tagline', 'description',
            'icon', 'theme_color', 'is_default', 'bio_override',
            'resume', 'experience_display', 'experience_years'
        ]


class RoleSkillSerializer(serializers.ModelSerializer):
    """Serializer for role-skill associations."""
    skill_name = serializers.CharField(source='skill.name', read_only=True)
    effective_proficiency = serializers.ReadOnlyField()
    
    class Meta:
        model = RoleSkill
        fields = [
            'id', 'skill', 'skill_name', 'is_primary', 'is_visible',
            'display_order', 'proficiency_override', 'effective_proficiency'
        ]


class RoleProjectSerializer(serializers.ModelSerializer):
    """Serializer for role-project associations."""
    project_title = serializers.CharField(source='project.title', read_only=True)
    
    class Meta:
        model = RoleProject
        fields = [
            'id', 'project', 'project_title', 'is_featured', 'is_visible',
            'display_order', 'contribution_note'
        ]


class RoleExperienceSerializer(serializers.ModelSerializer):
    """Serializer for role-experience associations."""
    company = serializers.CharField(source='experience.company', read_only=True)
    
    class Meta:
        model = RoleExperience
        fields = [
            'id', 'experience', 'company', 'is_visible',
            'display_order', 'relevance_note'
        ]


class CertificationSerializer(serializers.ModelSerializer):
    """Serializer for certifications."""
    is_valid = serializers.ReadOnlyField()
    
    class Meta:
        model = Certification
        fields = [
            'id', 'name', 'issuer', 'credential_id', 'credential_url',
            'issue_date', 'expiry_date', 'image', 'is_valid', 'display_order'
        ]


# Serializers for role-filtered content views
class SkillCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SkillCategory
        fields = ['id', 'name', 'order']


class SkillForRoleSerializer(serializers.ModelSerializer):
    """Skill serializer with role-specific metadata."""
    category = SkillCategorySerializer(read_only=True)
    is_primary = serializers.SerializerMethodField()
    display_order = serializers.SerializerMethodField()
    effective_proficiency = serializers.SerializerMethodField()
    proficiency_label = serializers.SerializerMethodField()
    
    class Meta:
        model = Skill
        fields = [
            'id', 'name', 'icon', 'proficiency', 'proficiency_label', 'category',
            'is_primary', 'display_order', 'effective_proficiency'
        ]
    
    def get_is_primary(self, obj):
        role_skill = self.context.get('role_skill')
        return role_skill.is_primary if role_skill else False
    
    def get_display_order(self, obj):
        role_skill = self.context.get('role_skill')
        return role_skill.display_order if role_skill else 0
    
    def get_effective_proficiency(self, obj):
        role_skill = self.context.get('role_skill')
        if role_skill and role_skill.proficiency_override:
            return role_skill.proficiency_override
        return obj.proficiency
    
    def get_proficiency_label(self, obj):
        labels = {1: 'Beginner', 2: 'Elementary', 3: 'Intermediate', 4: 'Advanced', 5: 'Expert'}
        return labels.get(obj.proficiency, 'Unknown')


class ProjectForRoleSerializer(serializers.ModelSerializer):
    """Project serializer with role-specific metadata."""
    is_featured = serializers.SerializerMethodField()
    display_order = serializers.SerializerMethodField()
    contribution_note = serializers.SerializerMethodField()
    tech_stack_list = serializers.ReadOnlyField()
    
    class Meta:
        model = Project
        fields = [
            'id', 'title', 'slug', 'short_description', 'description',
            'thumbnail', 'live_url', 'github_url', 'tech_stack', 'tech_stack_list',
            'is_featured', 'display_order', 'contribution_note', 'created_at'
        ]
    
    def get_is_featured(self, obj):
        role_project = self.context.get('role_project')
        return role_project.is_featured if role_project else obj.is_featured
    
    def get_display_order(self, obj):
        role_project = self.context.get('role_project')
        return role_project.display_order if role_project else 0
    
    def get_contribution_note(self, obj):
        role_project = self.context.get('role_project')
        return role_project.contribution_note if role_project else ''


class ExperienceForRoleSerializer(serializers.ModelSerializer):
    """Experience serializer with role-specific metadata."""
    display_order = serializers.SerializerMethodField()
    relevance_note = serializers.SerializerMethodField()
    technologies_list = serializers.ReadOnlyField()
    position = serializers.CharField(source='role', read_only=True)
    
    class Meta:
        model = Experience
        fields = [
            'id', 'company', 'position', 'location',
            'start_date', 'end_date', 'is_current', 'description',
            'technologies', 'technologies_list', 'display_order', 'relevance_note'
        ]
    
    def get_display_order(self, obj):
        role_experience = self.context.get('role_experience')
        return role_experience.display_order if role_experience else 0
    
    def get_relevance_note(self, obj):
        role_experience = self.context.get('role_experience')
        return role_experience.relevance_note if role_experience else ''


class RoleFullProfileSerializer(serializers.ModelSerializer):
    """
    Complete profile serializer for a role.
    Returns all content filtered and customized for the role.
    """
    experience_display = serializers.ReadOnlyField()
    experience_years = serializers.ReadOnlyField()
    skills = serializers.SerializerMethodField()
    projects = serializers.SerializerMethodField()
    experiences = serializers.SerializerMethodField()
    certifications = CertificationSerializer(many=True, read_only=True)
    profile = serializers.SerializerMethodField()
    
    class Meta:
        model = Role
        fields = [
            'id', 'slug', 'name', 'title', 'tagline', 'description',
            'icon', 'theme_color', 'is_default', 'bio_override', 'resume',
            'experience_display', 'experience_years',
            'profile', 'skills', 'projects', 'experiences', 'certifications'
        ]
    
    def get_profile(self, obj):
        """Get the main profile with role-specific overrides."""
        profile = Profile.objects.first()
        if not profile:
            return None
        
        return {
            'name': profile.full_name,
            'email': profile.email,
            'phone': profile.phone,
            'location': profile.location,
            'avatar': profile.avatar.url if profile.avatar else None,
            'bio': obj.bio_override if obj.bio_override else profile.bio,
            'github_url': profile.github_url,
            'linkedin_url': profile.linkedin_url,
            'twitter_url': profile.twitter_url,
        }
    
    def get_skills(self, obj):
        """Get skills associated with this role."""
        role_skills = obj.role_skills.filter(is_visible=True).select_related(
            'skill', 'skill__category'
        )
        result = []
        for rs in role_skills:
            skill_data = SkillForRoleSerializer(
                rs.skill,
                context={'role_skill': rs, 'request': self.context.get('request')}
            ).data
            result.append(skill_data)
        return result
    
    def get_projects(self, obj):
        """Get projects associated with this role."""
        role_projects = obj.role_projects.filter(is_visible=True).select_related('project')
        result = []
        for rp in role_projects:
            project_data = ProjectForRoleSerializer(
                rp.project,
                context={'role_project': rp, 'request': self.context.get('request')}
            ).data
            result.append(project_data)
        return result
    
    def get_experiences(self, obj):
        """Get experiences associated with this role."""
        role_experiences = obj.role_experiences.filter(is_visible=True).select_related('experience')
        result = []
        for re in role_experiences:
            exp_data = ExperienceForRoleSerializer(
                re.experience,
                context={'role_experience': re, 'request': self.context.get('request')}
            ).data
            result.append(exp_data)
        return result
