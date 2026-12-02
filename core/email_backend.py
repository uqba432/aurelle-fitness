
import requests

from django.conf import settings
from django.core.mail.backends.base import BaseEmailBackend
from email.utils import parseaddr


class BrevoEmailBackend(BaseEmailBackend):
    """
    Django email backend that sends emails through Brevo's HTTPS API.
    """

    API_URL = "https://api.brevo.com/v3/smtp/email"

    def send_messages(self, email_messages):
        if not email_messages:
            return 0

        api_key = getattr(settings, "BREVO_API_KEY", None)

        if not api_key:
            if self.fail_silently:
                return 0
            raise ValueError("BREVO_API_KEY is missing.")

        sent_count = 0

        for email_message in email_messages:
            try:
                from_name, from_email = parseaddr(
                    email_message.from_email or settings.DEFAULT_FROM_EMAIL
                )

                payload = {
                    "sender": {
                        "name": from_name or "Aurelle Fitness",
                        "email": from_email,
                    },
                    "to": [
                        {"email": address}
                        for address in email_message.to
                    ],
                    "subject": email_message.subject,
                }

                if email_message.cc:
                    payload["cc"] = [
                        {"email": address}
                        for address in email_message.cc
                    ]

                if email_message.bcc:
                    payload["bcc"] = [
                        {"email": address}
                        for address in email_message.bcc
                    ]

                if email_message.reply_to:
                    payload["replyTo"] = {
                        "email": email_message.reply_to[0]
                    }

                alternatives = getattr(
                    email_message, "alternatives", []
                )

                html_content = next(
                    (
                        content
                        for content, mimetype in alternatives
                        if mimetype == "text/html"
                    ),
                    None,
                )

                if html_content:
                    payload["htmlContent"] = html_content

                if email_message.content_subtype == "html":
                    payload["htmlContent"] = email_message.body
                else:
                    payload["textContent"] = email_message.body

                response = requests.post(
                    self.API_URL,
                    headers={
                        "api-key": api_key,
                        "accept": "application/json",
                        "content-type": "application/json",
                    },
                    json=payload,
                    timeout=30,
                )

                response.raise_for_status()
                sent_count += 1

            except Exception:
                if not self.fail_silently:
                    raise

        return sent_count
