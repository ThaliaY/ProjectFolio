from django.contrib import admin
from .models import Achievement, SiteStats

# Attributes that can be edited in admin view for the Achievement model
@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ('title', 'completed_count', 'order')
    list_editable = ('order',)

admin.site.register(SiteStats)
