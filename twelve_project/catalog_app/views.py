from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, DeleteView, UpdateView
from .models import *
from django.urls import reverse_lazy
from .forms import *

# Create your views here.

def about_company(request):
    return render(request, "about_company.html")

def all_products(request):
    return render(request, "all_products.html")

def basket(request):
    return render(request, "basket.html")

def categories(request):
    return render(request, "categories.html")

def contacts(request):
    return render(request, "contacts.html")

def how_find(request):
    return render(request, "how_find.html")

def main(request):
    return render(request, "main.html")

def products(request):
    return render(request, "products.html")

# class ClothesListView(ListView):
#     model = Tree
#     template_name = 'clothes/clothes_list.html'
#     context_object_name = 'clothes_list'

# class ClothesDetailView(DetailView):
#     model = Tree
#     template_name = 'clothes/clothes_detail.html'
#     context_object_name = 'clothes'

# class ClothesCreateView(CreateView):
#     model = Tree
#     form_class = ClothesForm
#     template_name = 'clothes/clothes_form.html'
#     success_url = reverse_lazy('clothes_list')

# class ClothesUpdateView(UpdateView):
#     model = Tree
#     form_class = ClothesForm
#     template_name = 'clothes/clothes_form.html'
#     success_url = reverse_lazy('clothes_list')

# class ClothesDeleteView(DeleteView):
#     model = Tree
#     template_name = 'clothes/clothes_confirm_delete.html'
#     success_url = reverse_lazy('clothes_list')

class CategoryListView(ListView):
    model = Category
    template_name = 'category/category_list.html'
    context_object_name = 'category_list'

class CategoryDetailView(DetailView):
    model = Category
    template_name = 'category/category_detail.html'
    context_object_name = 'category'

class CategoryCreateView(CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'category/category_form.html'
    success_url = reverse_lazy('categories')

class CategoryUpdateView(UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'category/category_form.html'
    success_url = reverse_lazy('categories')

class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'category/category_confirm_delete.html'
    context_object_name = 'category'
    success_url = reverse_lazy('categories')

class ProductCatalogView(ListView):
    model = Product
    template_name = 'products.html'
    context_object_name = 'product_list'

class ProductListView(ListView):
    model = Product
    template_name = 'product/product_list.html'
    context_object_name = 'product_list'

class ProductDetailView(DetailView):
    model = Product
    template_name = 'product/product_detail.html'
    context_object_name = 'product'

class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'product/product_form.html'
    success_url = reverse_lazy('all_products')

class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'product/product_form.html'
    success_url = reverse_lazy('all_products')

class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'product/product_confirm_delete.html'
    context_object_name = 'product'
    success_url = reverse_lazy('all_products')

class GradeListView(ListView):
    model = GradeDefinition
    template_name = 'grade/grade_list.html'
    context_object_name = 'grade_list'

class GradeDetailView(DetailView):
    model = GradeDefinition
    template_name = 'grade/grade_detail.html'
    context_object_name = 'grade'

class GradeCreateView(CreateView):
    model = GradeDefinition
    form_class = GradeDefinitionForm
    template_name = 'grade/grade_form.html'
    success_url = reverse_lazy('grade_list')

class GradeUpdateView(UpdateView):
    model = GradeDefinition
    form_class = GradeDefinitionForm
    template_name = 'grade/grade_form.html'
    success_url = reverse_lazy('grade_list')

class GradeDeleteView(DeleteView):
    model = GradeDefinition
    template_name = 'grade/grade_confirm_delete.html'
    context_object_name = 'grade'
    success_url = reverse_lazy('grade_list')

class ProviderListView(ListView):
    model = Provider
    template_name = 'provider/provider_list.html'
    context_object_name = 'provider_list'

class ProviderDetailView(DetailView):
    model = Provider
    template_name = 'provider/provider_detail.html'
    context_object_name = 'provider'

class ProviderCreateView(CreateView):
    model = Provider
    form_class = ProviderForm
    template_name = 'provider/provider_form.html'
    success_url = reverse_lazy('provider_list')

class ProviderUpdateView(UpdateView):
    model = Provider
    form_class = ProviderForm
    template_name = 'provider/provider_form.html'
    success_url = reverse_lazy('provider_list')

class ProviderDeleteView(DeleteView):
    model = Provider
    template_name = 'provider/provider_confirm_delete.html'
    context_object_name = 'provider'
    success_url = reverse_lazy('provider_list')

class SizeListView(ListView):
    model = LumberStandartSize
    template_name = 'size/size_list.html'
    context_object_name = 'size_list'

class SizeDetailView(DetailView):
    model = LumberStandartSize
    template_name = 'size/size_detail.html'
    context_object_name = 'size'

class SizeCreateView(CreateView):
    model = LumberStandartSize
    form_class = LumberStandartSizeForm
    template_name = 'size/size_form.html'
    success_url = reverse_lazy('size_list')

class SizeUpdateView(UpdateView):
    model = LumberStandartSize
    form_class = LumberStandartSizeForm
    template_name = 'size/size_form.html'
    success_url = reverse_lazy('size_list')

class SizeDeleteView(DeleteView):
    model = LumberStandartSize
    template_name = 'size/size_confirm_delete.html'
    context_object_name = 'size'
    success_url = reverse_lazy('size_list')