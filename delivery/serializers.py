from rest_framework import serializers

from .models import Delivery


class DeliverySerializer(serializers.ModelSerializer):
    class Meta:
        model = Delivery
        fields = ('id', 'name', 'age', 'phone', 'salary', 'created_at', 'last_modified')
