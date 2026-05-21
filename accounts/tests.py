from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AccountTests(TestCase):
    def test_register_creates_non_staff_user_and_logs_in(self):
        response = self.client.post(
            reverse('accounts:register'),
            {
                'username': 'buyer',
                'password1': 'StrongPass123!',
                'password2': 'StrongPass123!',
            },
        )

        self.assertRedirects(response, reverse('products:list'))
        user = User.objects.get(username='buyer')
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
        self.assertEqual(self.client.session['_auth_user_id'], str(user.pk))

    def test_logout_is_post_only(self):
        user = User.objects.create_user(username='buyer', password='StrongPass123!')
        self.client.force_login(user)

        get_response = self.client.get(reverse('accounts:logout'))
        self.assertEqual(get_response.status_code, 405)

        post_response = self.client.post(reverse('accounts:logout'))
        self.assertRedirects(post_response, reverse('products:list'))
