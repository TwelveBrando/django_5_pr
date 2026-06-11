from django.urls import path, include
from .views import *

urlpatterns = [
    path('about_company/', about_company, name='about_company'),
    path('contacts/', contacts, name='contacts'),
    path('how_find/', how_find, name='now_find'),
    path('products/', ProductCatalogView.as_view(), name='products'),
    path('basket/', basket, name='basket'),
    path('main/', main, name='main'),
    
    # path("clothes/", ClothesListView.as_view(), name="clothes_list"),
    # path("clothes/<int:pk>/", ClothesDetailView.as_view(), name='clothes_detail'),
    # path("clothes/create/", ClothesCreateView.as_view(), name='clothes_create'),
    # path("clothes/<int:pk>/update", ClothesUpdateView.as_view(), name='clothes_update'),
    # path("clothes/<int:pk>/delete", ClothesDeleteView.as_view(), name='clothes_delete'),

    path('categories/', CategoryListView.as_view(), name='categories'),
    path('categories/create/', CategoryCreateView.as_view(), name='category_create'),
    path('categories/<int:pk>/', CategoryDetailView.as_view(), name='category_detail'),
    path('categories/<int:pk>/update/', CategoryUpdateView.as_view(), name='category_update'),
    path('categories/<int:pk>/delete/', CategoryDeleteView.as_view(), name='category_delete'),

    path('all_products/', ProductListView.as_view(), name='all_products'),
    path('all_products/create/', ProductCreateView.as_view(), name='product_create'),
    path('all_products/<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
    path('all_products/<int:pk>/update/', ProductUpdateView.as_view(), name='product_update'),
    path('all_products/<int:pk>/delete/', ProductDeleteView.as_view(), name='product_delete'),

    path('grades/', GradeListView.as_view(), name='grade_list'),
    path('grades/create/', GradeCreateView.as_view(), name='grade_create'),
    path('grades/<int:pk>/', GradeDetailView.as_view(), name='grade_detail'),
    path('grades/<int:pk>/update/', GradeUpdateView.as_view(), name='grade_update'),
    path('grades/<int:pk>/delete/', GradeDeleteView.as_view(), name='grade_delete'),

    path('providers/', ProviderListView.as_view(), name='provider_list'),
    path('providers/create/', ProviderCreateView.as_view(), name='provider_create'),
    path('providers/<int:pk>/', ProviderDetailView.as_view(), name='provider_detail'),
    path('providers/<int:pk>/update/', ProviderUpdateView.as_view(), name='provider_update'),
    path('providers/<int:pk>/delete/', ProviderDeleteView.as_view(), name='provider_delete'),

    path('sizes/', SizeListView.as_view(), name='size_list'),
    path('sizes/create/', SizeCreateView.as_view(), name='size_create'),
    path('sizes/<int:pk>/', SizeDetailView.as_view(), name='size_detail'),
    path('sizes/<int:pk>/update/', SizeUpdateView.as_view(), name='size_update'),
    path('sizes/<int:pk>/delete/', SizeDeleteView.as_view(), name='size_delete'),


]
