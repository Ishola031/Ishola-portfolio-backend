
import logging

from rest_framework import generics, status
from rest_framework.permissions import AllowAny
from rest_framework.throttling import AnonRateThrottle
from rest_framework.response import Response

from .models import ContactMessage
from .serializers import ContactMessageSerializer
from .services import send_contact_notification
from notifications.services import send_contact_push_notification

logger = logging.getLogger(__name__)


class ContactRateThrottle(AnonRateThrottle):
    rate = '5/hour'


class ContactCreateAPIView(generics.CreateAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    permission_classes = [AllowAny]
    throttle_classes = [ContactRateThrottle]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        contact = serializer.save()

        try:
            response = send_contact_notification(contact)
            logger.info(
                'Contact notification sent. Resend response: %s',
                response
            )
        except Exception:
            logger.exception(
                'Failed to send contact notification for message %s',
                contact.id
            )
        try:
            send_contact_push_notification(contact)
        except Exception:
            logger.exception(
                'Failed to send push notification for contact %s',
                contact.id
            )

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )
