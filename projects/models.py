from django.db import models

# Create Projects model
class Project(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    skills = models.CharField(
        max_length=255,
        help_text="Comma-separated list (e.g. Unity 2D/3D, C#, Adobe Photoshop)"
    )
    preview_image = models.ImageField(
        upload_to='projects/',
        blank=True,
        null=True,
        help_text="Upload a custom screenshot or cover image for this project"
    )
    repo_url = models.URLField(blank=True, verbose_name="GitHub URL")
    itch_url = models.URLField(blank=True, verbose_name="itch.io URL")
    live_url = models.URLField(blank=True, verbose_name="Live Demo / Other URL")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title

    def skill_list(self):
        return [s.strip() for s in self.skills.split(',') if s.strip()]
