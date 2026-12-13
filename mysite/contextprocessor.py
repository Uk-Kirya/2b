from typing import Any
from django.http import HttpRequest
from django.conf import settings
from content.models import Variable


def context_all(request: HttpRequest) -> dict[str, Any]:

    context = {
        "recaptcha_site_key": (
            settings.RECAPTCHA_SITE_KEY.strip()
            if settings.RECAPTCHA_SITE_KEY.strip() and settings.RECAPTCHA_SECRET_KEY.strip()
            else ''
        ),
        "too": Variable.objects.get(name='too').title,
        "footer_text": Variable.objects.get(name='footer_text').text,
        "phone_1": Variable.objects.get(name='phone_1').title,
        "phone_2": Variable.objects.get(name='phone_2').title,
        "phone_3": Variable.objects.get(name='phone_3').title,
        "phone_4": Variable.objects.get(name='phone_4').title,
        "email": Variable.objects.get(name='email').title,
        "schedule": Variable.objects.get(name='schedule').title,
        "location": Variable.objects.get(name='location').title,
        "map": Variable.objects.get(name='map').text,
        "form_1": Variable.objects.get(name='form_1').title,
        "form_2": Variable.objects.get(name='form_2').title,
        "form_3": Variable.objects.get(name='form_3').text,
        "needs_consultation": Variable.objects.get(name='needs_consultation').title,
        "canal": Variable.objects.get(name='canal').title,
        "rasskaz": Variable.objects.get(name='rasskaz').title,
    }

    return context
