from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Role(models.Model):
    """
    Professional role/persona model.
    
    Each role represents a different professional identity (Mobile Developer, 
    Full Stack Developer, Cloud Engineer, etc.) that filters the portfolio content.
    """
    
    # Basic Info
    slug = models.SlugField(
        unique=True, 
        help_text="URL-friendly identifier (e.g., 'mobile-developer')"
    )
    name = models.CharField(
        max_length=100, 
        help_text="Display name (e.g., 'Mobile Developer')"
    )
    title = models.CharField(
        max_length=200, 
        help_text="Full title for hero section (e.g., 'Mobile App Developer')"
    )
    tagline = models.CharField(
        max_length=300, 
        blank=True,
        help_text="Short catchy phrase for this role"
    )
    description = models.TextField(
        blank=True,
        help_text="Detailed description of this role/expertise"
    )
    
    # Theming (Phase 3)
    theme_color = models.CharField(
        max_length=7, 
        default='#8B5CF6',
        help_text="Primary theme color in hex (e.g., #8B5CF6 for purple)"
    )
    icon = models.CharField(
        max_length=50, 
        blank=True,
        help_text="Icon identifier (e.g., 'mobile', 'code', 'cloud')"
    )
    
    # Display Settings
    is_active = models.BooleanField(
        default=True, 
        help_text="Whether this role is publicly visible"
    )
    is_default = models.BooleanField(
        default=False,
        help_text="Default role shown when no role is selected"
    )
    display_order = models.IntegerField(
        default=0, 
        help_text="Order in role switcher (lower = first)"
    )
    
    # Role-specific profile overrides
    bio_override = models.TextField(
        blank=True,
        help_text="Role-specific bio (overrides main profile bio if set)"
    )
    resume = models.FileField(
        upload_to='resumes/', 
        blank=True, 
        null=True,
        help_text="Role-specific resume/CV"
    )
    
    # Experience calculation
    experience_start_date = models.DateField(
        null=True, 
        blank=True,
        help_text="Start date for calculating experience in this role"
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['display_order', 'name']
        verbose_name = 'Professional Role'
        verbose_name_plural = 'Professional Roles'
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        # Ensure only one default role
        if self.is_default:
            Role.objects.filter(is_default=True).exclude(pk=self.pk).update(is_default=False)
        super().save(*args, **kwargs)
    
    @property
    def experience_years(self):
        """Calculate years of experience in this role."""
        if not self.experience_start_date:
            return None
        from datetime import date
        today = date.today()
        delta = today - self.experience_start_date
        years = delta.days / 365.25
        return round(years, 1)
    
    @property
    def experience_display(self):
        """Human-readable experience string."""
        if not self.experience_start_date:
            return None
        from datetime import date
        today = date.today()
        months = (today.year - self.experience_start_date.year) * 12 + (today.month - self.experience_start_date.month)
        years = months // 12
        remaining_months = months % 12
        
        if years >= 1:
            return f"{years}+ Years"
        return f"{remaining_months} Months"


class RoleSkill(models.Model):
    """
    Association between Role and Skill with role-specific metadata.
    
    Allows the same skill to appear in multiple roles with different
    prominence, ordering, or proficiency levels.
    """
    
    role = models.ForeignKey(
        Role, 
        on_delete=models.CASCADE, 
        related_name='role_skills'
    )
    skill = models.ForeignKey(
        'skills.Skill', 
        on_delete=models.CASCADE, 
        related_name='skill_roles'
    )
    
    # Role-specific settings
    is_primary = models.BooleanField(
        default=False, 
        help_text="Primary/featured skill for this role"
    )
    is_visible = models.BooleanField(
        default=True, 
        help_text="Show this skill for this role"
    )
    display_order = models.IntegerField(
        default=0, 
        help_text="Order within this role (lower = first)"
    )
    proficiency_override = models.IntegerField(
        null=True, 
        blank=True,
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Override skill proficiency for this role (1-5)"
    )
    
    class Meta:
        unique_together = ['role', 'skill']
        ordering = ['display_order', 'skill__name']
        verbose_name = 'Role-Skill Association'
        verbose_name_plural = 'Role-Skill Associations'
    
    def __str__(self):
        return f"{self.role.name} - {self.skill.name}"
    
    @property
    def effective_proficiency(self):
        """Return override proficiency or fall back to skill's default."""
        return self.proficiency_override or self.skill.proficiency


class RoleProject(models.Model):
    """
    Association between Role and Project with role-specific metadata.
    
    Allows projects to be tagged to multiple roles with different
    descriptions of contribution and display settings.
    """
    
    role = models.ForeignKey(
        Role, 
        on_delete=models.CASCADE, 
        related_name='role_projects'
    )
    project = models.ForeignKey(
        'projects.Project', 
        on_delete=models.CASCADE, 
        related_name='project_roles'
    )
    
    # Role-specific settings
    is_featured = models.BooleanField(
        default=False, 
        help_text="Featured project for this role"
    )
    is_visible = models.BooleanField(
        default=True, 
        help_text="Show this project for this role"
    )
    display_order = models.IntegerField(
        default=0, 
        help_text="Order within this role (lower = first)"
    )
    contribution_note = models.TextField(
        blank=True,
        help_text="Role-specific contribution description (e.g., 'Built the Flutter mobile app')"
    )
    
    class Meta:
        unique_together = ['role', 'project']
        ordering = ['-is_featured', 'display_order', '-project__created_at']
        verbose_name = 'Role-Project Association'
        verbose_name_plural = 'Role-Project Associations'
    
    def __str__(self):
        return f"{self.role.name} - {self.project.title}"


class RoleExperience(models.Model):
    """
    Association between Role and Experience with role-specific metadata.
    
    Allows work experiences to be tagged to multiple roles with
    relevance notes explaining how that experience relates to the role.
    """
    
    role = models.ForeignKey(
        Role, 
        on_delete=models.CASCADE, 
        related_name='role_experiences'
    )
    experience = models.ForeignKey(
        'experience.Experience', 
        on_delete=models.CASCADE, 
        related_name='experience_roles'
    )
    
    # Role-specific settings
    is_visible = models.BooleanField(
        default=True, 
        help_text="Show this experience for this role"
    )
    display_order = models.IntegerField(
        default=0, 
        help_text="Order within this role (lower = first)"
    )
    relevance_note = models.TextField(
        blank=True,
        help_text="Note explaining relevance to this role"
    )
    
    class Meta:
        unique_together = ['role', 'experience']
        ordering = ['display_order', '-experience__start_date']
        verbose_name = 'Role-Experience Association'
        verbose_name_plural = 'Role-Experience Associations'
    
    def __str__(self):
        return f"{self.role.name} - {self.experience.company}"


class Certification(models.Model):
    """
    Professional certifications linked to roles.
    """
    
    name = models.CharField(max_length=200)
    issuer = models.CharField(max_length=200, help_text="Issuing organization")
    credential_id = models.CharField(max_length=100, blank=True)
    credential_url = models.URLField(blank=True, help_text="Verification URL")
    issue_date = models.DateField()
    expiry_date = models.DateField(null=True, blank=True)
    image = models.ImageField(upload_to='certifications/', blank=True, null=True)
    
    # Role association (many-to-many)
    roles = models.ManyToManyField(
        Role, 
        related_name='certifications',
        blank=True,
        help_text="Roles this certification is relevant to"
    )
    
    is_visible = models.BooleanField(default=True)
    display_order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['display_order', '-issue_date']
        verbose_name = 'Certification'
        verbose_name_plural = 'Certifications'
    
    def __str__(self):
        return f"{self.name} - {self.issuer}"
    
    @property
    def is_valid(self):
        """Check if certification is still valid."""
        if not self.expiry_date:
            return True
        from datetime import date
        return self.expiry_date >= date.today()
