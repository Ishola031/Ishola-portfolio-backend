
from django.urls import path

from .views import (
    TechnologyListView,
    ProjectListAPIView,
    ProjectDetailView,
    ServiceListView,
    FAQListView,
    SiteSettingsView,
    health_check
)

urlpatterns = [
    path('technologies/', TechnologyListView.as_view(), name='technologies'),

    path('projects/', ProjectListAPIView.as_view(), name='projects'),
    path('projects/<slug:slug>/', ProjectDetailView.as_view(), name='project-detail'),

    path('services/', ServiceListView.as_view(), name='services'),

    path('faqs/', FAQListView.as_view(), name='faqs'),

    path('settings/', SiteSettingsView.as_view(), name='site-settings'),
    path('health/', health_check, name='health-check'),
]
