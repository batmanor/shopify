from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Delivery
from .serializers import DeliverySerializer


def staff_required_response(user):
    return None \
    if user.is_staff or user.is_superuse \
    else Response(
        {'detail': 'Staff access required.'},
        status=status.HTTP_403_FORBIDDEN
    )

class DeliveryListCreateAPI(ListCreateAPIView):
    queryset = Delivery.objects.all()
    serializer_class = DeliverySerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        denied = staff_required_response(request.user)
        if denied:
            return denied

        return super().create(request, *args, **kwargs)

class DeliveryDetailAPI(RetrieveUpdateDestroyAPIView):
    queryset = Delivery.objects.all()
    serializer_class = DeliverySerializer
    permission_classes = [IsAuthenticated]

    def update(self, request, *args, **kwargs):
        denied = staff_required_response(request.user)
        if denied:
            return denied

        return super().update(request, *args, **kwargs)

    def partial_update(self, request, *args, **kwargs):
        denied = staff_required_response(request.user)
        if denied:
            return denied

        return super().partial_update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        denied = staff_required_response(request.user)
        if denied:
            return denied

        return super().destroy(request, *args, **kwargs)
# @api_view(['GET', 'POST'])
# @permission_classes([IsAuthenticated])
# def delivery_list_create(request):
#     if request.method == 'GET':
#         serializer = DeliverySerializer(Delivery.objects.all(), many=True)
#         return Response(serializer.data)

#     denied = staff_required_response(request.user)
#     if denied is not None:
#         return denied

#     serializer = DeliverySerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# @api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
# @permission_classes([IsAuthenticated])
# def delivery_detail(request, pk):
#     delivery = get_object_or_404(Delivery, pk=pk)

#     if request.method == 'GET':
#         return Response(DeliverySerializer(delivery).data)

#     denied = staff_required_response(request.user)
#     if denied is not None:
#         return denied

#     if request.method == 'DELETE':
#         delivery.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

#     serializer = DeliverySerializer(delivery, data=request.data, partial=request.method == 'PATCH')
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data)
#     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
