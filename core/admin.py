from django.contrib import admin
from .models import Profile, ResearchItem

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'subtitle', 'github_url', 'linkedin_url')

@admin.register(ResearchItem)
class ResearchItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'meta', 'order')
    list_editable = ('order',)
