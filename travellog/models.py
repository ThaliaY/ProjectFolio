from django.db import models
from projects.models import Project

# Create Destination model to represent a travel destination
class Destination(models.Model):
    country_name = models.CharField(max_length=100)
    city_or_region = models.CharField(max_length=100, blank=True)
    map_x = models.FloatField(help_text="Horizontal pin position on map (0 to 100%)")
    map_y = models.FloatField(help_text="Vertical pin position on map (0 to 100%)")
    summary = models.TextField()
    # Optional foreign key to a related project (can be empty if there are no projects)
    related_project = models.ForeignKey(
        Project, on_delete=models.SET_NULL, null=True, blank=True,
        help_text="Optional project tied to this trip (FR-11)"
    )

    def __str__(self):
        return f"{self.country_name} ({self.city_or_region})" if self.city_or_region else self.country_name

# Create DestinationPhoto model to represent a destination photo
class DestinationPhoto(models.Model):
    destination = models.ForeignKey(Destination, related_name='photos', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='destinations/')
    caption = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f"Photo for {self.destination.country_name}"

# Create Postcard model to represent a destination postcard sent by a user
class Postcard(models.Model):
    destination = models.ForeignKey(Destination, related_name='postcards', on_delete=models.CASCADE)
    sender_name = models.CharField(max_length=60)
    message = models.CharField(max_length=280, help_text="Max 280 characters (FR-19)")
    image = models.ImageField(upload_to='postcards/', blank=True, null=True)
    is_approved = models.BooleanField(default=False, help_text="Check to display publicly (FR-20)")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        status = "Approved" if self.is_approved else "Pending"
        return f"[{status}] Postcard from {self.sender_name} ({self.destination.country_name})"
