from django.urls import path, include
from .views import *

urlpatterns = [
    path('about_company/', about_company, name='about_company'),
    path('contacts/', contacts, name='contacts'),
    path('how_find/', how_find, name='now_find'),
    path('products/', products, name='products'),
    path('categories/', categories, name='categories'),
    path('all_products/', all_products, name='all_products'),
    path('basket/', basket, name='basket'),
    path('main/', main, name='main'),
]
