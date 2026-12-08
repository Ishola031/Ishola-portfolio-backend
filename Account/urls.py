from django.urls import path
from .views import (
    AdminLoginAPIView,
    AdminLogoutAPIView,
    AdminTokenRefreshAPIView,
    AdminAuthStatusAPIView,
    AdminProfileAPIView,
    AdminPasswordChangeAPIView,
    csrf_cookie
)


urlpatterns = [
    path('login/', AdminLoginAPIView.as_view(), name='admin-login'),
    path('logout/', AdminLogoutAPIView.as_view(), name='admin-logout'),
    path('token/refresh/', AdminTokenRefreshAPIView.as_view(), name='admin-token-refresh'),
    path('status/', AdminAuthStatusAPIView.as_view(), name='admin-auth-status'),
    path('profile/', AdminProfileAPIView.as_view(), name='admin-profile'),
    path('password/change/', AdminPasswordChangeAPIView.as_view(), name='admin-password-change'),
    path('csrf/', csrf_cookie),
]
