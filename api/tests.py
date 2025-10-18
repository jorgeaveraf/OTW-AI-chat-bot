from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse


class ChatbotViewTests(APITestCase):

    def setUp(self):
        self.client = APIClient()
        self.url = reverse('ask')
        self.client.credentials(HTTP_AUTHORIZATION='254eca5a-84e1-4526-9a4c-a21343019b3b')

    def test_post_missing_mobile_with_customer_id(self):
        data = {
            'chat_id': '12345',
            'question': 'What is the weather like today?',
            'customer_id': '67890',
            'chanel_unique_name': 'client123'
        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(response.data['error'], 'Mobile number is required with customer_id')

    def test_post_invalid_data(self):
        data = {
            'chat_id': '12345',
            'question': 'What is the weather like today?',
            'chanel_unique_name': 'client123'
        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('customer_id', response.data)
