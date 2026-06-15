from .views import *
from rest_framework import routers

urlpatterns = [

]

router = routers.SimpleRouter()
router.register('category', CategoryViewSet, basename='category')
router.register('product', ProductViewSet, basename='product')
router.register('size', LumberStandartSizeViewSet, basename='size')
router.register('grade', GradeDefinitionViewSet, basename='grade')
router.register('service', AdditionalServiceViewSet, basename='service')
router.register('provider', ProviderViewSet, basename='provider')
router.register('batch', ProductBatchViewSet, basename='batch')
router.register('order', CustomerOrderViewSet, basename='order')
router.register('information', AdditionalInformationViewSet, basename='information')

urlpatterns += router.urls 