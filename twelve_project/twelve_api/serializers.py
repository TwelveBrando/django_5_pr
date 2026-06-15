from rest_framework import serializers
from catalog_app.models import *

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = [
            'name',
            'description',
            'photo'
        ]

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            'unit_choices',
            'name',
            'description',
            'unit',
            'is_active',
            'category'
        ]

class LumberStandartSizeSerializer(serializers.ModelSerializer):
    class Meta:
        model = LumberStandartSize
        fields = [
            'width',
            'thickness',
            'name_repr',
            'is_beam'
        ]

class GradeDefinitionSerializer(serializers.ModelSerializer):
    class Meta:
        model = GradeDefinition
        fields = [
            'grade_name',
            'description',
            'price_coefficient',
            'photo_example',
        ]

class AdditionalServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdditionalService
        fields = [
            'price_type_choices',
            'unit_choices',
            'name',
            'price_type',
            'price_value',
            'unit',
            'is_active',
        ]

class ProviderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Provider
        fields = [
            'name',
            'contact_person',
            'phone',
            'email',
            'address',
            'inn',
            'rating',
            'photo_log',
        ]

class ProductBatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductBatch
        fields = [
            'lenght',
            'quantity',
            'price_per_unit',
            'arrival_date',
            'product',
            'provider',
            'size',
            'grade'
        ]

class CustomerOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerOrder
        fields = [
            'status_choices',
            'order_date',
            'status',
            'total_amount',
            'delivery_address',
            'comment',
            'user',
            'product_batches'
        ]

class AdditionalInformationSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdditionalInformation
        fields = [
            'customer_order',
            'product_batch',
            'quantity',
            'price_fixed',
            'services'
        ]
