from django import forms
# from .models import Tree
from .models import Category, Product, LumberStandartSize, GradeDefinition, Provider

# class ClothesForm(forms.ModelForm):
#     class Meta:
#         model = Tree
#         fields = ['name', 'description', 'price', 'size', 'color', 'photo', 'category', 'collection']

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description', 'photo']

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'unit','is_active', 'category']

class LumberStandartSizeForm(forms.ModelForm):
    class Meta:
        model = LumberStandartSize
        fields = ['width', 'thickness', 'name_repr', 'is_beam']

class GradeDefinitionForm(forms.ModelForm):
    class Meta:
        model = GradeDefinition
        fields = ['grade_name', 'description', 'price_coefficient', 'photo_example']

class ProviderForm(forms.ModelForm):
    class Meta:
        model = Provider
        fields = ['name', 'contact_person', 'phone', 'email', 'address', 'inn', 'rating', 'photo_logo']