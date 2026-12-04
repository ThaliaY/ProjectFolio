from django.contrib import admin
from .models import ContactMessage

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('subject', 'sender_name', 'sender_email', 'send_copy', 'created_at')
    readonly_fields = ('created_at',)
