from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('general-info/', views.general_info_view, name='general_info'),
    path('government/', views.government_view, name='government'),
    path('contact-us/', views.contact_us_view, name='contact_us'),
    
]