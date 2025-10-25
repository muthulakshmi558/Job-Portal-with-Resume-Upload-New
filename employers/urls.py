from django.urls import path
from . import views

app_name = 'employers'

urlpatterns = [
    path('post-job/', views.post_job, name='post_job'),
    path('job-list/', views.job_list, name='job_list'),
    path('applicants/<int:job_id>/', views.applicant_list, name='applicant_list'),
]
