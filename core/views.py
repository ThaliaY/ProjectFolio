from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie
from achievements.models import SiteStats

@ensure_csrf_cookie
def home(request):
    stats, _ = SiteStats.objects.get_or_create(id=1)
    is_new_visitor = not request.COOKIES.get('pf_visitor')

    if is_new_visitor:
        stats.total_visitors += 1
        stats.save()

    response = render(request, 'core/home.html')

    if is_new_visitor:
        response.set_cookie('pf_visitor', '1', max_age=31536000, samesite='Lax')

    return response
