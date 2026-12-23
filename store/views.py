from django.shortcuts import get_object_or_404
from django.db.models import Count

# from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.mixins import ListModelMixin, CreateModelMixin
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet
from .models import Product, Collection
from .serializers import ProductSerializers, CollectionSerializers
from rest_framework import status



# Create your views here.
class ProductViewSet(ModelViewSet):
    queryset = Product.object.all()
    serializer_class = ProductSerializers

    def get_serializer_context(self):
        return {'request':self.request}

    def delete(self, request, pk):
        product = get_object_or_404(Product, pk=id)

        if product.orderitems.count() > 0:
            return Response({'error':'product cannot be deleted because it is associated with order item'})
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    


class CollectionViewSet(ModelViewSet):
    queryset = Collection.objects.annotate(
        products_count=Count('products')).all()
    serializer_class = CollectionSerializers



    def delete(self, request, pk):
        collection = get_object_or_404(Collection, pk=pk)
        if collection.products.count() > 0:
            return Response({'error':'collection cannot be delated because it includes one or more products.'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        collection.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)