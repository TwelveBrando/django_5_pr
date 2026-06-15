from django import forms
# from .models import Tree
from .models import Category, Product, LumberStandartSize, GradeDefinition, Provider
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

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

class RegistrationForm(UserCreationForm):
    username = forms.CharField(
        label='Логин пользователя',
        widget=forms.TextInput(attrs={'class':'form-control',}),
    )
    email = forms.CharField(
        label='Электронная почта',
        widget=forms.EmailInput(attrs={'class':'form-control',}),
    )
    password1 = forms.CharField(
        label='Придумайте пароль',
        widget=forms.PasswordInput(attrs={'class':'form-control',}),
    )
    password2 = forms.CharField(
        label='Повторите пароль',
        widget=forms.PasswordInput(attrs={'class':'form-control',}),
    )
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label='Логин пользователя',
        widget=forms.TextInput(attrs={'class':'form-control',}),
        min_length=2
    )
    password = forms.CharField(
        label='Введите пароль',
        widget=forms.PasswordInput(attrs={'class':'form-control',}),
    )