from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from catalog_app.models import ProductBatch, Order, Pos_order
from .basket import Basket
from .forms import *

def basket_detail(request):
    basket = Basket(request)
    return render(request, 'basket/detail.html', {'basket': basket})

def basket_remove(request, product_id):
    basket = Basket(request)
    product_batch = get_object_or_404(ProductBatch, pk=product_id)
    basket.remove(product_batch)
    return redirect('basket_detail')

def basket_clear(request):
    basket = Basket(request)
    basket.clear()
    return redirect('basket_detail')

@require_POST
def basket_add(request, product_id):
    basket = Basket(request)
    product_batch = get_object_or_404(ProductBatch, pk=product_id)
    form = BasketAddProductForm(request.POST)
    if form.is_valid():
        cd = form.cleaned_data
        basket.add(
            product_batch=product_batch,
            count=cd['count'],
            update_count=cd['reload'],
        )
    return redirect('basket_detail')

@login_required
def basket_buy(request):
    basket = Basket(request)
    if len(basket) <= 0:
        return redirect('products')
    form = OrderForm(request.POST)
    if form.is_valid():
        order = Order.objects.create(
            buyer_firstname=form.cleaned_data['buyer_firstname'],
            buyer_name=form.cleaned_data['buyer_name'],
            buyer_surname=form.cleaned_data['buyer_surname'],
            comment=form.cleaned_data['comment'],
            delivery_address=form.cleaned_data['delivery_address'],
            delivery_type=form.cleaned_data['delivery_type'],
            price=basket.get_total_price(),
            user=request.user
        )
        for item in basket:
            pos_order = Pos_order.objects.create(
                product_batch=item['product_batch'],
                count=item['count'],
                order=order,
            )
        basket.clear()
    return redirect('basket_detail')

@login_required
def open_order(request):
    context = {'form_order': OrderForm()}
    return render(request, 'order/order_form.html', context)

@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-date_create').prefetch_related(
        'pos_order_set__product_batch__product',
        'pos_order_set__product_batch__size',
        'pos_order_set__product_batch__grade',
    )
    return render(request, 'order/my_orders.html', {'orders': orders})