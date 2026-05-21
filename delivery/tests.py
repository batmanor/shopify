from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Delivery


class DeliveryApiTests(TestCase):
    def setUp(self):
        self.delivery = Delivery.objects.create(name='Ali', age=32, phone='5551234', salary=3000)
        self.user = User.objects.create_user(username='buyer', password='StrongPass123!')
        self.staff = User.objects.create_user(username='staff', password='StrongPass123!', is_staff=True)

    def test_anonymous_denied_and_logged_in_get_allowed(self):
        url = reverse('delivery:list')

        anonymous_response = self.client.get(url)
        self.assertEqual(anonymous_response.status_code, 403)

        self.client.force_login(self.user)
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'application/json')
        self.assertEqual(response.json()[0]['name'], 'Ali')

    def test_normal_user_cannot_create_delivery(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse('delivery:list'),
            {'name': 'Sara', 'age': 28, 'phone': '5559999', 'salary': 3500},
            content_type='application/json',
        )

        self.assertEqual(response.status_code, 403)
        self.assertFalse(Delivery.objects.filter(name='Sara').exists())

    def test_staff_can_crud_delivery(self):
        self.client.force_login(self.staff)

        create_response = self.client.post(
            reverse('delivery:list'),
            {'name': 'Sara', 'age': 28, 'phone': '5559999', 'salary': 3500},
            content_type='application/json',
        )
        self.assertEqual(create_response.status_code, 201)
        created_id = create_response.json()['id']

        detail_url = reverse('delivery:detail', args=[created_id])
        update_response = self.client.patch(detail_url, {'salary': 4000}, content_type='application/json')
        self.assertEqual(update_response.status_code, 200)
        self.assertEqual(update_response.json()['salary'], 4000)

        delete_response = self.client.delete(detail_url)
        self.assertEqual(delete_response.status_code, 204)
        self.assertFalse(Delivery.objects.filter(pk=created_id).exists())
