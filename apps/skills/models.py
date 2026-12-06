from django.db import models


class SkillCategory(models.Model):
    """Category for grouping skills."""
    
    name = models.CharField(max_length=100)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Skill Category'
        verbose_name_plural = 'Skill Categories'
    
    def __str__(self):
        return self.name


class Skill(models.Model):
    """Technical skill model."""
    
    PROFICIENCY_CHOICES = [
        (1, 'Beginner'),
        (2, 'Elementary'),
        (3, 'Intermediate'),
        (4, 'Advanced'),
        (5, 'Expert'),
    ]
    
    name = models.CharField(max_length=100)
    category = models.ForeignKey(
        SkillCategory, 
        on_delete=models.CASCADE, 
        related_name='skills'
    )
    proficiency = models.IntegerField(choices=PROFICIENCY_CHOICES, default=3)
    icon = models.CharField(
        max_length=100, 
        blank=True, 
        help_text="Icon name or URL (e.g., 'react', 'python')"
    )
    is_visible = models.BooleanField(default=True, help_text="Global visibility - hide from all views")
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['category__order', 'order', 'name']
    
    def __str__(self):
        return f"{self.name} ({self.category.name})"
