import json
import logging

from django.conf import settings
from pywebpush import webpush, WebPushException

from .models import PushSubscription

logger = logging.getLogger(__name__)


def send_contact_push_notification(contact):
    payload = {
        'title': 'New Contact Message',
        'body': (
            f'{contact.name} sent you a new message.'
        ),
        'url': '/admin/messages',
        'tag': f'contact-{contact.id}',
    }

    subscriptions = PushSubscription.objects.filter(is_active=True)

    for subscription in subscriptions:
        try:
            webpush(
                subscription_info={
                    'endpoint': subscription.endpoint,
                    'keys': {
                        'p256dh': subscription.p256dh,
                        'auth': subscription.auth,
                    },
                },
                data=json.dumps(payload),
                vapid_private_key=settings.WEBPUSH_VAPID_PRIVATE_KEY,
                vapid_claims={
                    'sub': settings.WEBPUSH_VAPID_SUBJECT,
                },
            )

        except WebPushException as error:
            response = getattr(error, 'response', None)
            status_code = getattr(response, 'status_code', None)

            logger.exception(
                'Push notification failed for subscription %s',
                subscription.id,
            )

            if status_code in (404, 410):
                subscription.is_active = False
                subscription.save(update_fields=['is_active'])

        except Exception:
            logger.exception(
                'Unexpected push notification error for subscription %s',
                subscription.id,
            )