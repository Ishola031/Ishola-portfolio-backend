
import html
import resend

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured


def send_contact_notification(contact):
    if not settings.RESEND_API_KEY:
        raise ImproperlyConfigured(
            "RESEND_API_KEY is not configured."
        )

    if not settings.CONTACT_NOTIFICATION_EMAIL:
        raise ImproperlyConfigured(
            "CONTACT_NOTIFICATION_EMAIL is not configured."
        )

    resend.api_key = settings.RESEND_API_KEY

    name = html.escape(contact.name)
    email = html.escape(contact.email)
    subject = html.escape(contact.subject)
    message = html.escape(contact.message).replace("\n", "<br>")

    email_html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>New Portfolio Enquiry</title>
    </head>

    <body style="
        margin: 0;
        padding: 35px 15px;
        background-color: #080d0b;
        font-family: Arial, Helvetica, sans-serif;
        color: #e5e7eb;
    ">

        <div style="
            max-width: 600px;
            margin: 0 auto;
            background-color: #111916;
            border: 1px solid #26352e;
            border-radius: 14px;
            overflow: hidden;
        ">

            <!-- Header -->
            <div style="
                padding: 28px 32px;
                background-color: #14221b;
                border-bottom: 1px solid #26352e;
            ">
                <div style="
                    font-size: 22px;
                    font-weight: bold;
                    color: #ffffff;
                ">
                    Ishola<span style="color: #01bb88;">.</span>
                </div>

                <p style="
                    margin: 8px 0 0;
                    color: #9ca3af;
                    font-size: 13px;
                ">
                    Portfolio Notification
                </p>
            </div>

            <!-- Main Content -->
            <div style="padding: 32px;">

                <div style="
                    display: inline-block;
                    padding: 7px 12px;
                    border-radius: 30px;
                    background-color: #123c2d;
                    color: #34d399;
                    font-size: 11px;
                    font-weight: bold;
                    letter-spacing: 1px;
                    text-transform: uppercase;
                ">
                    New Message
                </div>

                <h1 style="
                    margin: 20px 0 10px;
                    color: #ffffff;
                    font-size: 25px;
                    line-height: 1.3;
                ">
                    You've received a new enquiry!
                </h1>

                <p style="
                    margin: 0;
                    color: #9ca3af;
                    font-size: 14px;
                    line-height: 1.8;
                ">
                    Someone has reached out through your portfolio
                    contact form. Here are the details.
                </p>

                <!-- Sender Details -->
                <div style="
                    margin-top: 28px;
                    padding: 22px;
                    background-color: #18231e;
                    border: 1px solid #2a3931;
                    border-radius: 10px;
                ">

                    <p style="
                        margin: 0 0 18px;
                        color: #01bb88;
                        font-size: 12px;
                        font-weight: bold;
                        letter-spacing: 1px;
                        text-transform: uppercase;
                    ">
                        Sender Information
                    </p>

                    <div style="margin-bottom: 16px;">
                        <p style="
                            margin: 0 0 5px;
                            color: #89958e;
                            font-size: 12px;
                        ">Full Name</p>

                        <p style="
                            margin: 0;
                            color: #ffffff;
                            font-size: 14px;
                            font-weight: bold;
                        ">{name}</p>
                    </div>

                    <div style="margin-bottom: 16px;">
                        <p style="
                            margin: 0 0 5px;
                            color: #89958e;
                            font-size: 12px;
                        ">Email Address</p>

                        <p style="
                            margin: 0;
                            font-size: 14px;
                        ">
                            <a href="mailto:{email}" style="
                                color: #34d399;
                                text-decoration: none;
                            ">{email}</a>
                        </p>
                    </div>

                    <div>
                        <p style="
                            margin: 0 0 5px;
                            color: #89958e;
                            font-size: 12px;
                        ">Subject</p>

                        <p style="
                            margin: 0;
                            color: #ffffff;
                            font-size: 14px;
                            font-weight: bold;
                        ">{subject}</p>
                    </div>

                </div>

                <!-- Message -->
                <div style="margin-top: 28px;">

                    <p style="
                        margin: 0 0 12px;
                        color: #01bb88;
                        font-size: 12px;
                        font-weight: bold;
                        letter-spacing: 1px;
                        text-transform: uppercase;
                    ">
                        Message
                    </p>

                    <div style="
                        padding: 20px;
                        background-color: #0d1511;
                        border-left: 3px solid #01bb88;
                        border-radius: 5px;
                        color: #d1d5db;
                        font-size: 14px;
                        line-height: 1.9;
                        overflow-wrap: anywhere;
                    ">
                        {message}
                    </div>

                </div>

                <!-- Reply Button -->
                <div style="
                    margin-top: 30px;
                    text-align: center;
                ">
                    <a href="mailto:{email}?subject=Re: {subject}"
                       style="
                        display: inline-block;
                        padding: 14px 28px;
                        background-color: #01bb88;
                        border-radius: 7px;
                        color: #06130e;
                        font-size: 14px;
                        font-weight: bold;
                        text-decoration: none;
                    ">
                        Reply to Sender &rarr;
                    </a>
                </div>

            </div>

            <!-- Footer -->
            <div style="
                padding: 22px 32px;
                background-color: #0d1511;
                border-top: 1px solid #26352e;
                text-align: center;
            ">
                <p style="
                    margin: 0;
                    color: #89958e;
                    font-size: 12px;
                    line-height: 1.8;
                ">
                    This notification was sent because someone
                    submitted your portfolio contact form.
                </p>

                <p style="
                    margin: 12px 0 0;
                    color: #526158;
                    font-size: 11px;
                ">
                    &copy; Ishola Portfolio. All rights reserved.
                </p>
            </div>

        </div>

    </body>
    </html>
    """

    params = {
        "from": f"Ishola Portfolio <{settings.RESEND_FROM_EMAIL}>",
        "to": [settings.CONTACT_NOTIFICATION_EMAIL],
        "reply_to": contact.email,
        "subject": f"New Portfolio Enquiry: {contact.subject}",
        "html": email_html,
        "text": (
            f"New Portfolio Enquiry\n\n"
            f"Name: {contact.name}\n"
            f"Email: {contact.email}\n"
            f"Subject: {contact.subject}\n\n"
            f"Message:\n{contact.message}"
        ),
    }

    return resend.Emails.send(params)
