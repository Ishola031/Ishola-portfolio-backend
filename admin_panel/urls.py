
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    AdminDashboardAPIView,
    AdminProjectViewSet,
    AdminProjectImageViewSet,
    AdminTechnologyViewSet,
    AdminServiceViewSet,
    AdminFAQViewSet,
    AdminContactMessageViewSet,
    AdminSiteSettingsAPIView,
)


router = DefaultRouter()

router.register(
    'projects',
    AdminProjectViewSet,
    basename='admin-projects'
)

router.register(
    'project-images',
    AdminProjectImageViewSet,
    basename='admin-project-images'
)

router.register(
    'technologies',
    AdminTechnologyViewSet,
    basename='admin-technologies'
)

router.register(
    'services',
    AdminServiceViewSet,
    basename='admin-services'
)

router.register(
    'faqs',
    AdminFAQViewSet,
    basename='admin-faqs'
)

router.register(
    'messages',
    AdminContactMessageViewSet,
    basename='admin-messages'
)


urlpatterns = [
    path('dashboard/', AdminDashboardAPIView.as_view(), name='admin-dashboard'),

    path('settings/', AdminSiteSettingsAPIView.as_view(), name='admin-settings'),

    path('', include(router.urls)),
]
