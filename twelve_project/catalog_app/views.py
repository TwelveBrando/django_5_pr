from django.shortcuts import render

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






