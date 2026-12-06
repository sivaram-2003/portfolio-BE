from django.db import models


class Experience(models.Model):
    """Work experience model."""
    
    company = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    location = models.CharField(max_length=100, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    is_current = models.BooleanField(default=False)
    description = models.TextField()
    technologies = models.CharField(
        max_length=500, 
        blank=True,
        help_text="Comma-separated list of technologies used"
    )
    is_visible = models.BooleanField(default=True, help_text="Global visibility - hide from all views")
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order', '-start_date']
        verbose_name = 'Work Experience'
        verbose_name_plural = 'Work Experiences'
    
    def __str__(self):
        return f"{self.role} at {self.company}"
    
    @property
    def technologies_list(self):
        """Return technologies as a list."""
        if self.technologies:
            return [tech.strip() for tech in self.technologies.split(',')]
        return []


class Education(models.Model):
    """Education model."""
    
    institution = models.CharField(max_length=200)
    degree = models.CharField(max_length=200)
    field_of_study = models.CharField(max_length=200)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    description = models.TextField(blank=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order', '-start_date']
        verbose_name = 'Education'
        verbose_name_plural = 'Education'
    
    def __str__(self):
        return f"{self.degree} - {self.institution}"
