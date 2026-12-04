from django.urls import path
from . import views

app_name = 'travellog'

urlpatterns = [
    path('postcard/<int:destination_id>/', views.submit_postcard, name='submit_postcard'),
]
