from django.contrib import admin
from .models import Favorite, Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', "price", 'category')
    list_filter = ('name', 'price', 'category')
    search_fields = ('name', 'description')


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('owner', 'product', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('owner__username', 'product__name')
