# from django.urls import path

# from . import views

# app_name = 'products'

# urlpatterns = [
#     path('', views.product_list, name='list'),
#     path('products/add/', views.product_create, name='add'),
#     path('products/<int:pk>/', views.product_detail, name='detail'),
#     path('products/<int:pk>/edit/', views.product_update, name='edit'),
#     path('products/<int:pk>/delete/', views.product_delete, name='delete'),
#     path('products/<int:pk>/favorite/', views.favorite_add, name='favorite_add'),
#     path('products/<int:pk>/unfavorite/', views.favorite_remove, name='favorite_remove'),
#     path('favorites/', views.favorite_list, name='favorites'),
# ]

from django.urls import path
from .views import (
    ProductListView,
    ProductCreateView,
    ProductDetailView,
    ProductUpdateView,
    ProductDeleteView,
    FavoriteAddView,
    FavoriteRemoveView,
    FavoriteListView,
)

app_name = 'products'

urlpatterns = [
    path('', ProductListView.as_view(), name='list'),
    path('products/add/', ProductCreateView.as_view(), name='add'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='detail'),
    path('products/<int:pk>/edit/', ProductUpdateView.as_view(), name='edit'),
    path('products/<int:pk>/delete/', ProductDeleteView.as_view(), name='delete'),
    path('products/<int:pk>/favorite/', FavoriteAddView.as_view(), name='favorite_add'),
    path('products/<int:pk>/unfavorite/', FavoriteRemoveView.as_view(), name='favorite_remove'),
    path('favorites/', FavoriteListView.as_view(), name='favorites'),
]