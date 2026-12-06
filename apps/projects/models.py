from django.db import models


class Project(models.Model):
    """Portfolio project model."""
    
    STATUS_CHOICES = [
        ('completed', 'Completed'),
        ('in_progress', 'In Progress'),
        ('planned', 'Planned'),
    ]
    
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    short_description = models.CharField(max_length=300)
    description = models.TextField()
    
    # Images
    thumbnail = models.ImageField(upload_to='projects/thumbnails/')
    
    # Tech stack stored as comma-separated values
    tech_stack = models.CharField(
        max_length=500, 
        help_text="Comma-separated list of technologies (e.g., React, Django, PostgreSQL)"
    )
    
    # Links
    live_url = models.URLField(blank=True, help_text="Live demo URL")
    github_url = models.URLField(blank=True, help_text="GitHub repository URL")
    
    # Meta
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='completed')
    is_featured = models.BooleanField(default=False, help_text="Show on homepage")
    is_visible = models.BooleanField(default=True, help_text="Global visibility - hide from all views")
    order = models.IntegerField(default=0, help_text="Display order (lower = first)")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = 'Project'
        verbose_name_plural = 'Projects'
    
    def __str__(self):
        return self.title
    
    @property
    def tech_stack_list(self):
        """Return tech stack as a list."""
        return [tech.strip() for tech in self.tech_stack.split(',')]


class ProjectImage(models.Model):
    """Additional images for a project."""
    
    project = models.ForeignKey(
        Project, 
        on_delete=models.CASCADE, 
        related_name='images'
    )
    image = models.ImageField(upload_to='projects/gallery/')
    caption = models.CharField(max_length=200, blank=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"{self.project.title} - Image {self.order}"
