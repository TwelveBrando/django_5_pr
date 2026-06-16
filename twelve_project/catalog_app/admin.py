from django.contrib import admin

# Register your models here.

from .models import *

# @admin.register(Category)
# class CategoryAdmin(admin.ModelAdmin):
#     pass

# @admin.register(Collection)
# class CollectionAdmin(admin.ModelAdmin):
#     pass

# @admin.register(Tree)
# class TreeAdmin(admin.ModelAdmin):
#     pass

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    pass

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    pass

@admin.register(LumberStandartSize)
class LumberStandartSizeAdmin(admin.ModelAdmin):
    pass

@admin.register(GradeDefinition)
class GradeDefinitionAdmin(admin.ModelAdmin):
    pass

@admin.register(AdditionalService)
class AdditionalServiceAdmin(admin.ModelAdmin):
    pass

@admin.register(Provider)
class ProviderAdmin(admin.ModelAdmin):
    pass

@admin.register(ProductBatch)
class ProductBatchAdmin(admin.ModelAdmin):
    pass

@admin.register(CustomerOrder)
class CustomerOrderAdmin(admin.ModelAdmin):
    pass

@admin.register(AdditionalInformation)
class AdditionalInformationAdmin(admin.ModelAdmin):
    pass

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['pk', 'user', 'buyer_firstname', 'buyer_name', 'price', 'date_create']
    list_filter = ['user', 'delivery_type', 'date_create']

@admin.register(Pos_order)
class Pos_orderAdmin(admin.ModelAdmin):
    pass
