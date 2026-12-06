from django.db import models


class Profile(models.Model):
    """Personal profile information - only one instance should exist."""
    
    full_name = models.CharField(max_length=100)
    title = models.CharField(max_length=200, help_text="e.g., Full Stack Developer")
    bio = models.TextField(help_text="Short bio/about me")
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    location = models.CharField(max_length=100, blank=True)
    
    # Profile image
    avatar = models.ImageField(upload_to='profile/', blank=True, null=True)
    
    # Resume
    resume = models.FileField(upload_to='resume/', blank=True, null=True)
    
    # Social links
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    website_url = models.URLField(blank=True)
    
    # Active role (for default display)
    active_role = models.ForeignKey(
        'roles.Role',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='active_profiles',
        help_text="Default role to display when visiting the portfolio"
    )
    
    # Meta
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Profile'
        verbose_name_plural = 'Profile'
    
    def __str__(self):
        return self.full_name
    
    def save(self, *args, **kwargs):
        # Ensure only one profile exists
        if not self.pk and Profile.objects.exists():
            # Update existing profile instead of creating new
            existing = Profile.objects.first()
            self.pk = existing.pk
        super().save(*args, **kwargs)
