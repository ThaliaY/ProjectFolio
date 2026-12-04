from django.db import models

class Project(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    skills = models.CharField(max_length=200, help_text="Comma-separated (e.g. Python, Django, JS)")
    embed_url = models.URLField(blank=True, help_text="Optional URL for playable web game/demo")
    repo_url = models.URLField(blank=True, help_text="GitHub or external project link")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title
