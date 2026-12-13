import io
import json
from unittest.mock import patch
from urllib.error import URLError

from django.contrib.messages import get_messages
from django.contrib.messages.storage.fallback import FallbackStorage
from django.contrib.sessions.middleware import SessionMiddleware
from django.test import RequestFactory, SimpleTestCase, override_settings
from django.template.loader import render_to_string

from .views import ApplicationView


class ApplicationRecaptchaTests(SimpleTestCase):
    def setUp(self):
        self.factory = RequestFactory()

    def submit(self, token=None):
        data = {'name': 'Тест', 'company': 'Компания', 'phone': '+7 777 123 45 67'}
        if token is not None:
            data['g-recaptcha-response'] = token
        request = self.factory.post('/application/', data, HTTP_REFERER='/contacts/')
        SessionMiddleware(lambda request: None).process_request(request)
        request._messages = FallbackStorage(request)
        with patch('content.views.Application.objects.create') as create, patch('content.views.send_mail') as send:
            response = ApplicationView.as_view()(request)
        return response, list(get_messages(request)), create, send

    @override_settings(RECAPTCHA_SITE_KEY='', RECAPTCHA_SECRET_KEY='')
    @patch('content.views.urlopen')
    def test_without_keys_submits_without_verification(self, verify):
        response, _, create, send = self.submit()
        self.assertEqual(response.status_code, 302)
        create.assert_called_once()
        send.assert_called_once()
        verify.assert_not_called()

    @override_settings(RECAPTCHA_SITE_KEY='site', RECAPTCHA_SECRET_KEY='')
    @patch('content.views.urlopen')
    def test_incomplete_configuration_disables_verification(self, verify):
        _, _, create, _ = self.submit()
        create.assert_called_once()
        verify.assert_not_called()

    @override_settings(RECAPTCHA_SITE_KEY='site', RECAPTCHA_SECRET_KEY='secret')
    @patch('content.views.urlopen')
    def test_missing_token_rejects_submission(self, verify):
        _, messages, create, send = self.submit()
        self.assertIn('не робот', str(messages[0]))
        create.assert_not_called()
        send.assert_not_called()
        verify.assert_not_called()

    @override_settings(RECAPTCHA_SITE_KEY='site', RECAPTCHA_SECRET_KEY='secret')
    @patch('content.views.urlopen')
    def test_successful_verification_submits(self, verify):
        verify.return_value.__enter__.return_value = io.BytesIO(json.dumps({'success': True}).encode())
        _, _, create, send = self.submit('valid-token')
        create.assert_called_once()
        send.assert_called_once()
        verification_request = verify.call_args.args[0]
        self.assertEqual(verification_request.full_url, 'https://www.google.com/recaptcha/api/siteverify')
        self.assertIn(b'response=valid-token', verification_request.data)
        self.assertIn(b'secret=secret', verification_request.data)

    @override_settings(RECAPTCHA_SITE_KEY='site', RECAPTCHA_SECRET_KEY='secret')
    @patch('content.views.urlopen')
    def test_failed_or_unavailable_verification_rejects_submission(self, verify):
        for result in (b'{"success": false}', b'invalid json', URLError('unavailable')):
            with self.subTest(result=result):
                if isinstance(result, Exception):
                    verify.side_effect = result
                else:
                    verify.side_effect = None
                    verify.return_value.__enter__.return_value = io.BytesIO(result)
                _, messages, create, send = self.submit('token')
                self.assertIn('reCAPTCHA', str(messages[0]))
                create.assert_not_called()
                send.assert_not_called()

    def test_widget_is_rendered_only_when_key_is_provided(self):
        self.assertNotIn('g-recaptcha', render_to_string('includes/recaptcha.html', {}))
        html = render_to_string('includes/recaptcha.html', {'recaptcha_site_key': 'site'})
        self.assertIn('data-sitekey="site"', html)
        self.assertIn('recaptcha/api.js', html)
