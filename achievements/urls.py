from django.urls import path
from . import views

app_name = 'achievements'

urlpatterns = [
    path('', views.index, name='index'),
    path('toggle/<int:achievement_id>/', views.toggle_achievement, name='toggle'),
]
