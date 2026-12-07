from django.contrib import admin
from .models import Project


# Attributes that can be edited in admin view for the Project model
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'repo_url', 'itch_url', 'live_url')
    list_editable = ('order',)
