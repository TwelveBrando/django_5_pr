from django.shortcuts import render
from .serializers import *
from rest_framework import viewsets
from catalog_app.models import *
from .permission import *
from rest_framework.filters import SearchFilter

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [CustomPermissions]
    pagination_class = PaginationPage
    filter_backends = [SearchFilter]
    search_fields = ['name', 'description']

class LumberStandartSizeViewSet(viewsets.ModelViewSet):
    queryset = LumberStandartSize.objects.all()
    serializer_class = LumberStandartSizeSerializer
    permission_classes = [CustomPermissions]
    pagination_class = PaginationPage
    filter_backends = [SearchFilter]
    search_fields = ['name_repr', 'width']

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [CustomPermissions]
    pagination_class = PaginationPage
    filter_backends = [SearchFilter]
    search_fields = ['name', 'description']

class GradeDefinitionViewSet(viewsets.ModelViewSet):
    queryset = GradeDefinition.objects.all()
    serializer_class = GradeDefinitionSerializer
    permission_classes = [CustomPermissions]
    pagination_class = PaginationPage
    filter_backends = [SearchFilter]
    search_fields = ['grade_name', 'description']

class AdditionalServiceViewSet(viewsets.ModelViewSet):
    queryset = AdditionalService.objects.all()
    serializer_class = AdditionalServiceSerializer
    permission_classes = [CustomPermissions]
    pagination_class = PaginationPage
    filter_backends = [SearchFilter]
    search_fields = ['name', 'price_value']

class ProviderViewSet(viewsets.ModelViewSet):
    queryset = Provider.objects.all()
    serializer_class = ProviderSerializer
    permission_classes = [CustomPermissions]
    pagination_class = PaginationPage
    filter_backends = [SearchFilter]
    search_fields = ['name', 'contact_person']

class ProductBatchViewSet(viewsets.ModelViewSet):
    queryset = ProductBatch.objects.all()
    serializer_class = ProductBatchSerializer
    permission_classes = [CustomPermissions]
    pagination_class = PaginationPage
    filter_backends = [SearchFilter]
    search_fields = ['price_per_unit', 'quantity']

class CustomerOrderViewSet(viewsets.ModelViewSet):
    queryset = CustomerOrder.objects.all()
    serializer_class = CustomerOrderSerializer
    permission_classes = [CustomPermissions]
    pagination_class = PaginationPage
    filter_backends = [SearchFilter]
    search_fields = ['status', 'comment']

class AdditionalInformationViewSet(viewsets.ModelViewSet):
    queryset = AdditionalInformation.objects.all()
    serializer_class = AdditionalInformationSerializer
    permission_classes = [CustomPermissions]
    pagination_class = PaginationPage
    filter_backends = [SearchFilter]
    search_fields = ['quantity', 'price_fixed']

