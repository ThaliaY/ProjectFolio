from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_POST
from .models import Achievement, SiteStats

def _get_completed_ids(request):
    raw = request.COOKIES.get('completed_achievements', '')
    return [int(x) for x in raw.split(',') if x.isdigit()]

@ensure_csrf_cookie
def index(request):
    stats, _ = SiteStats.objects.get_or_create(id=1)
    is_new_visitor = not request.COOKIES.get('pf_visitor')

    if is_new_visitor:
        stats.total_visitors += 1
        stats.save()

    completed_ids = _get_completed_ids(request)
    achievements = Achievement.objects.all()

    achievement_data = [
        {
            'obj': ach,
            'is_completed': ach.id in completed_ids,
            'percentage': ach.completion_percentage(stats.total_visitors),
        }
        for ach in achievements
    ]

    response = render(request, 'achievements/index.html', {
        'achievement_data': achievement_data,
        'total_count': achievements.count(),
        'user_completed_count': len(completed_ids),
    })

    if is_new_visitor:
        response.set_cookie('pf_visitor', '1', max_age=31536000, samesite='Lax')

    return response


@require_POST
def toggle_achievement(request, achievement_id):
    achievement = get_object_or_404(Achievement, id=achievement_id)
    stats, _ = SiteStats.objects.get_or_create(id=1)
    if stats.total_visitors == 0:
        stats.total_visitors = 1
        stats.save()

    completed_ids = _get_completed_ids(request)

    if achievement.id in completed_ids:
        completed_ids.remove(achievement.id)
        achievement.completed_count = max(0, achievement.completed_count - 1)
        completed = False
    else:
        completed_ids.append(achievement.id)
        achievement.completed_count += 1
        completed = True

    achievement.save()

    response = JsonResponse({
        'completed': completed,
        'percentage': achievement.completion_percentage(stats.total_visitors),
        'user_completed_count': len(completed_ids),
    })
    cookie_val = ','.join(str(i) for i in completed_ids)
    response.set_cookie('completed_achievements', cookie_val, max_age=31536000, samesite='Lax')
    return response
