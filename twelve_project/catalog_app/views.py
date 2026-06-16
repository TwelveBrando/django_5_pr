from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, DeleteView, UpdateView
from .models import *
from django.urls import reverse_lazy
from .forms import *
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required, permission_required
from django.utils.decorators import method_decorator
from django.shortcuts import redirect
from basket.forms import *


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

class CategoryListView(ListView):
    model = Category
    template_name = 'category/category_list.html'
    context_object_name = 'category_list'

class CategoryDetailView(DetailView):
    model = Category
    template_name = 'category/category_detail.html'
    context_object_name = 'category'

@method_decorator(permission_required('catalog_app.add_category'), name='dispatch')
class CategoryCreateView(CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'category/category_form.html'
    success_url = reverse_lazy('categories')

@method_decorator(permission_required('catalog_app.change_category'), name='dispatch')
class CategoryUpdateView(UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'category/category_form.html'
    success_url = reverse_lazy('categories')

@method_decorator(permission_required('catalog_app.delete_category'), name='dispatch')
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

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form_basket'] = BasketAddProductForm()
        return context
    
@method_decorator(permission_required('catalog_app.add_product'), name='dispatch')
class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'product/product_form.html'
    success_url = reverse_lazy('all_products')

@method_decorator(permission_required('catalog_app.change_product'), name='dispatch')
class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'product/product_form.html'
    success_url = reverse_lazy('all_products')

@method_decorator(permission_required('catalog_app.delete_product'), name='dispatch')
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

@method_decorator(permission_required('catalog_app.add_gradedefinition'), name='dispatch')
class GradeCreateView(CreateView):
    model = GradeDefinition
    form_class = GradeDefinitionForm
    template_name = 'grade/grade_form.html'
    success_url = reverse_lazy('grade_list')

@method_decorator(permission_required('catalog_app.change_gradedefinition'), name='dispatch')
class GradeUpdateView(UpdateView):
    model = GradeDefinition
    form_class = GradeDefinitionForm
    template_name = 'grade/grade_form.html'
    success_url = reverse_lazy('grade_list')

@method_decorator(permission_required('catalog_app.delete_gradedefinition'), name='dispatch')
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

@method_decorator(permission_required('catalog_app.add_provider'), name='dispatch')
class ProviderCreateView(CreateView):
    model = Provider
    form_class = ProviderForm
    template_name = 'provider/provider_form.html'
    success_url = reverse_lazy('provider_list')

@method_decorator(permission_required('catalog_app.change_provider'), name='dispatch')
class ProviderUpdateView(UpdateView):
    model = Provider
    form_class = ProviderForm
    template_name = 'provider/provider_form.html'
    success_url = reverse_lazy('provider_list')

@method_decorator(permission_required('catalog_app.delete_provider'), name='dispatch')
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

@method_decorator(permission_required('catalog_app.add_lumberstandartsize'), name='dispatch')
class SizeCreateView(CreateView):
    model = LumberStandartSize
    form_class = LumberStandartSizeForm
    template_name = 'size/size_form.html'
    success_url = reverse_lazy('size_list')

@method_decorator(permission_required('catalog_app.change_lumberstandartsize'), name='dispatch')
class SizeUpdateView(UpdateView):
    model = LumberStandartSize
    form_class = LumberStandartSizeForm
    template_name = 'size/size_form.html'
    success_url = reverse_lazy('size_list')

@method_decorator(permission_required('catalog_app.delete_lumberstandartsize'), name='dispatch')
class SizeDeleteView(DeleteView):
    model = LumberStandartSize
    template_name = 'size/size_confirm_delete.html'
    context_object_name = 'size'
    success_url = reverse_lazy('size_list')

def login_user(request):
    if request.method =='POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            if request.GET.get('next'):
                return redirect(request.GET.get('next'))
            return redirect('main')
    else:
        form = LoginForm
    context = {
        'form': form
    }
    return render(request, 'auth/login.html', context)

def registration_user(request):
    if request.method =='POST':
        form = RegistrationForm(data=request.POST)
        if form.is_valid():
            login(request, form.save())
            if request.GET.get('next'):
                return redirect(request.GET.get('next'))
            return redirect('main')
    else:
        form = RegistrationForm
    context = {
        'form': form
    }
    return render(request, 'auth/registration.html', context)

def logout_user(request):
    logout(request)
    return redirect('main')
