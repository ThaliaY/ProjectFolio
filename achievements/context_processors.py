from .models import Achievement, SiteStats
from .views import _get_completed_ids

# Context processor to provide achievement data to templates
def achievements_context(request):
    stats, _ = SiteStats.objects.get_or_create(id=1)
    completed_ids = _get_completed_ids(request)
    achievements = Achievement.objects.all()

    data = [
        {
            'obj': ach,
            'is_completed': ach.id in completed_ids,
            'percentage': ach.completion_percentage(stats.total_visitors),
        }
        for ach in achievements
    ]
    return {
        'achievement_data': data,
        'ach_total_count': len(achievements),
        'ach_user_count': len(completed_ids),
    }
