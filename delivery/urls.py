# from django.urls import path

# from . import views

# app_name = 'delivery'

# urlpatterns = [
#     path('deliveries/', views.delivery_list_create, name='list'),
#     path('deliveries/<int:pk>/', views.delivery_detail, name='detail'),
# ]

from django.urls import path

from .views import DeliveryListCreateAPI, DeliveryDetailAPI

app_name = 'delivery'

urlpatterns = [
    path('deliveries/', DeliveryListCreateAPI.as_view(), name='list'),
    path('deliveries/<int:pk>/', DeliveryDetailAPI.as_view(), name='detail'),
]