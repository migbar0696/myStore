from rest_framework import serializers
from .models import Product, Collection
from decimal import Decimal

class CollectionSerializers(serializers.ModelSerializer):
    class Meta:
        model = Collection
        fields = ['id', 'title', 'product_count']

    product_count = serializers.SerializerMethodField(method_name= 'get_product_count')

    def get_product_count(self, collection:Collection):
        return collection.products.count()


class ProductSerializers(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'title','description', 'slug', 'inventory', 'unit_price', 'price_with_tax', 'collection']
    
    price_with_tax = serializers.SerializerMethodField(method_name="calculate_tax")

    # collection = serializers.HyperlinkedRelatedField(       #-- using Hyperlink
    #     queryset = Collection.objects.all(),
    #     view_name = 'collection-detail'
    # )

    # collection = collectionSerializers()      #--using Nested Object

    # collection = serializers.StringRelatedField()     #--using String

    # collection = serializers.PrimaryKeyRelatedField(      #-- using PrimaryKey
    #     queryset= Collection.objects.all()
    # )


    def calculate_tax(self, product:Product):
        return product.unit_price * Decimal(1.1)