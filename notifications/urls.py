from django.urls import path
from .views import (
    PushPublicKeyAPIView,
    PushSubscribeAPIView,
    PushUnsubscribeAPIView,
)

urlpatterns = [
    path('public-key/', PushPublicKeyAPIView.as_view()),
    path('subscribe/', PushSubscribeAPIView.as_view()),
    path('unsubscribe/', PushUnsubscribeAPIView.as_view()),
]