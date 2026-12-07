from django.db import models

# ContactMessage Model to save contact message sent by a user
class ContactMessage(models.Model):
    sender_name = models.CharField(max_length=100)
    sender_email = models.EmailField()
    subject = models.CharField(max_length=150)
    message = models.TextField()
    send_copy = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.subject} — from {self.sender_name} ({self.sender_email})"
