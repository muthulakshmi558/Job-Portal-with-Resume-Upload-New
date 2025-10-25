from django.urls import path
from . import views

app_name = 'interviews'

urlpatterns = [
    path('schedule/', views.schedule_interview, name='schedule_interview'),
]
