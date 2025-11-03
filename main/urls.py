from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.home, name='home'),
    path('jobs/register/', views.jobs_register, name='jobs_register'),
    path('jobs/success/', views.jobs_success, name='jobs_success'),
    path('properties/', views.properties, name='properties'),
    path('properties/<int:pk>/', views.property_detail, name='property_detail'),
    path('dashboard/applicants/', views.admin_applicants, name='admin_applicants'),
]
