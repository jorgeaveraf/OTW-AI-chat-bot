from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse


class TranslateDocumentViewTests(APITestCase):

    def setUp(self):
        self.client = APIClient()
        self.client.credentials(HTTP_AUTHORIZATION='254eca5a-84e1-4526-9a4c-a21343019b3b')
        self.valid_payload = {
            'document': 'Sample document',
            'system_prompt': 'Translate this document.',
            'pb_id': '12345'
        }
        self.invalid_payload = {
            'document': '',
            'system_prompt': '',
            'pb_id': ''
        }

    def test_translate_internal_document_valid_payload(self):
        response = self.client.post(
            reverse('internal_document'),
            data=self.valid_payload,
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'Success, the internal document will be translated.')

    def test_translate_internal_document_invalid_payload(self):
        response = self.client.post(
            reverse('internal_document'),
            data=self.invalid_payload,
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_translate_client_document_valid_payload(self):
        response = self.client.post(
            reverse('client_document'),
            data=self.valid_payload,
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'Success, the client document will be translated.')

    def test_translate_client_document_invalid_payload(self):
        response = self.client.post(
            reverse('client_document'),
            data=self.invalid_payload,
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
