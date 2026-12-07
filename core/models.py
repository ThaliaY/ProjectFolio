from django.db import models

# Create Profile models
class Profile(models.Model):
    name = models.CharField(max_length=100, default="Thalia Ysassi")
    subtitle = models.CharField(
        max_length=150,
        default="B.S. in Computer Science & Engineering • UNR"
    )
    bio = models.TextField()
    avatar = models.ImageField(
        upload_to='profile/',
        blank=True,
        null=True,
        help_text="Upload your custom avatar image"
    )
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    skills = models.CharField(
        max_length=300,
        blank=True,
        help_text="Comma-separated tools & languages (e.g. Unity 2D/3D, C#, Python, Adobe Photoshop)"
    )

    def __str__(self):
        return self.name

    def skill_list(self):
        return [s.strip() for s in self.skills.split(',') if s.strip()]

# Create ResearchItem model
class ResearchItem(models.Model):
    title = models.CharField(max_length=200)
    meta = models.CharField(
        max_length=150,
        blank=True,
        help_text="Lab, course, or conference info (e.g. CS 420 Research • UNR • 2026)"
    )
    description = models.TextField()
    link_label = models.CharField(
        max_length=60,
        default="View Poster / Paper",
        blank=True
    )
    link_url = models.URLField(blank=True, help_text="Optional URL to paper, poster, or repo")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title
