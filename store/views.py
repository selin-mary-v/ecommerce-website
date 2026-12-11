from django.shortcuts import render, get_object_or_404, redirect
from .models import Product

def home(request):
    query = request.GET.get('q', '')
    if query:
        products = Product.objects.filter(name__icontains=query)
    else:
        products = Product.objects.all()
    cart = request.session.get('cart', {})
    count = sum(cart.values())
    return render(request, 'home.html', {'products': products, 'query': query, 'count': count})

def detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'detail.html', {'p': product})

def add_to_cart(request, id):
    cart = request.session.get('cart', {})
    cart[str(id)] = cart.get(str(id), 0) + 1
    request.session['cart'] = cart
    return redirect('cart')

def cart_view(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0
    for pid, qty in cart.items():
        p = get_object_or_404(Product, id=int(pid))
        subtotal = p.price * qty
        total += subtotal
        items.append({'p': p, 'qty': qty, 'subtotal': subtotal})
    return render(request, 'cart.html', {'items': items, 'total': total})

def remove_from_cart(request, id):
    cart = request.session.get('cart', {})
    if str(id) in cart:
        del cart[str(id)]
    request.session['cart'] = cart
    return redirect('cart')