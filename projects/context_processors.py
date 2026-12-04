from .models import Project

def projects_list(request):
    return {'all_projects': Project.objects.all()}
