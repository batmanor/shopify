from django.contrib import admin
from .models import Delivery
# Register your models here.

@admin.register(Delivery)
class DeliveryAdmin(admin.ModelAdmin):
    list_display = ('name', "salary")
    list_filter = ('salary', 'created_at')
    search_fields = ('name',)
