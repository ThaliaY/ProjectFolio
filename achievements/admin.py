from django.contrib import admin
from .models import Achievement, SiteStats

@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ('title', 'completed_count', 'order')
    list_editable = ('order',)

admin.site.register(SiteStats)
