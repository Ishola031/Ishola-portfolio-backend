from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated

from admin_panel.permissions import IsAdminUser
from .models import PushSubscription



class PushPublicKeyAPIView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def get(self, request):
        from django.conf import settings

        return Response({
            'public_key': settings.WEBPUSH_VAPID_PUBLIC_KEY
        })


class PushSubscribeAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    def post(self, request):
        subscription = request.data

        endpoint = subscription.get('endpoint')
        keys = subscription.get('keys', {})

        if not endpoint or not keys.get('p256dh') or not keys.get('auth'):
            return Response(
                {'detail': 'Invalid push subscription.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        PushSubscription.objects.update_or_create(
            endpoint=endpoint,
            defaults={
                'p256dh': keys['p256dh'],
                'auth': keys['auth'],
                'user_agent': request.META.get('HTTP_USER_AGENT', ''),
                'is_active': True,
            }
        )

        return Response(
            {'detail': 'Push notifications enabled.'},
            status=status.HTTP_201_CREATED
        )


class PushUnsubscribeAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    def post(self, request):
        endpoint = request.data.get('endpoint')

        if not endpoint:
            return Response(
                {'detail': 'Subscription endpoint is required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        PushSubscription.objects.filter(endpoint=endpoint).update(
            is_active=False
        )

        return Response({'detail': 'Push notifications disabled.'})



