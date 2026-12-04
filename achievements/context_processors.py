from .models import Achievement, SiteStats

def achievements_context(request):
    stats, _ = SiteStats.objects.get_or_create(id=1)
    raw = request.COOKIES.get('completed_achievements', '')
    completed_ids = [int(x) for x in raw.split(',') if x.isdigit()]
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
        'ach_total_count': achievements.count(),
        'ach_user_count': len(completed_ids),
    }
