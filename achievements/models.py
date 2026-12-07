from django.db import models

# Model of an achievement in the system
class Achievement(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    completed_count = models.PositiveIntegerField(default=0)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title

    # Calculate the completion percentage based on total visitors
    def completion_percentage(self, total_visitors):
        if total_visitors <= 0:
            return 0.0
        pct = (self.completed_count / total_visitors) * 100
        return round(min(pct, 100.0), 1)

# Model to track site statistics (i.e., total unique visitors)
class SiteStats(models.Model):
    total_visitors = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"Total Unique Visitors: {self.total_visitors}"
