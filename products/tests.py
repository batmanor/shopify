from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Favorite, Product


class ProductViewTests(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name='Coffee',
            description='Fresh roasted coffee',
            price=Decimal('12.50'),
            category='Grocery',
        )
        self.user = User.objects.create_user(username='buyer', password='StrongPass123!')
        self.staff = User.objects.create_user(username='staff', password='StrongPass123!', is_staff=True)

    def test_guest_can_browse_product_list_and_detail(self):
        list_response = self.client.get(reverse('products:list'))
        detail_response = self.client.get(reverse('products:detail', args=[self.product.pk]))

        self.assertEqual(list_response.status_code, 200)
        self.assertContains(list_response, 'Coffee')
        self.assertEqual(detail_response.status_code, 200)
        self.assertContains(detail_response, 'Fresh roasted coffee')

    def test_product_mutations_are_staff_only(self):
        add_url = reverse('products:add')
        edit_url = reverse('products:edit', args=[self.product.pk])
        delete_url = reverse('products:delete', args=[self.product.pk])

        self.assertEqual(self.client.get(add_url).status_code, 302)

        self.client.force_login(self.user)
        self.assertEqual(self.client.get(add_url).status_code, 403)
        self.assertEqual(self.client.get(edit_url).status_code, 403)
        self.assertEqual(self.client.post(delete_url).status_code, 403)

        self.client.force_login(self.staff)
        self.assertEqual(self.client.get(add_url).status_code, 200)
        create_response = self.client.post(
            add_url,
            {
                'name': 'Tea',
                'description': 'Black tea',
                'price': '8.25',
                'category': 'Grocery',
            },
        )
        created = Product.objects.get(name='Tea')
        self.assertRedirects(create_response, reverse('products:detail', args=[created.pk]))

    def test_favorite_add_remove_and_duplicate_prevention(self):
        self.client.force_login(self.user)
        add_url = reverse('products:favorite_add', args=[self.product.pk])
        remove_url = reverse('products:favorite_remove', args=[self.product.pk])

        self.client.post(add_url)
        self.client.post(add_url)
        self.assertEqual(Favorite.objects.filter(owner=self.user, product=self.product).count(), 1)

        favorites_response = self.client.get(reverse('products:favorites'))
        self.assertEqual(favorites_response.status_code, 200)
        self.assertContains(favorites_response, 'Coffee')

        self.client.post(remove_url)
        self.assertFalse(Favorite.objects.filter(owner=self.user, product=self.product).exists())

    def test_staff_cannot_use_favorites(self):
        self.client.force_login(self.staff)

        response = self.client.post(reverse('products:favorite_add', args=[self.product.pk]))

        self.assertEqual(response.status_code, 403)
        self.assertFalse(Favorite.objects.exists())
