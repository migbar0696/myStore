from django.shortcuts import get_object_or_404
# from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product
from .serializers import productSerializers
from rest_framework import status


# Create your views here.

@api_view(['GET', 'POST'])
def product_list(request):
    if request.method == 'GET':
        queryset = Product.objects.select_related('collection').all()
        serializer = productSerializers(queryset, many=True, context={'request':request})
        return Response(serializer.data)
    else:
        serializer = productSerializers(data=request.data)
        #serializer.validated_data
        return Response('ok')


@api_view()
def product_detail(request, id):
    product = get_object_or_404(Product, pk=id)
    serializer = productSerializers(product, context={'request':request})
    return Response(serializer.data)

@api_view()
def collection_detail(request, pk):
    return Response('ok')
