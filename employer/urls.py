from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.employer_login_view, name='employer_login'),
    path('logout/', views.employer_logout, name='employer_logout'),
    path('dashboard/', views.employer_dashboard, name='employer_dashboard'),
    path('post-job/', views.post_job, name='post_job'),
    path('my-jobs/', views.my_jobs, name='my_jobs'),
]
