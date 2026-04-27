from django.shortcuts import render, get_object_or_404,redirect
from .models import Category, Product
from django.contrib import messages
def home(request):
    categories = Category.objects.all()
    featured_products = Product.objects.filter(is_active=True).order_by('-id')[:3]
    print(f"DEBUG: Found {featured_products.count()} featured products")
    return render(request, 'home.html', {
        'categories': categories,
        'featured_products': featured_products
    })
 
def product_list(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=category, is_active=True)
    return render(request, 'product_list.html', {'category': category, 'products': products})
 
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'product_detail.html', {'product': product})

def all_products(request):
    products = Product.objects.filter(is_active=True).order_by('-id')
    return render(request, 'product_list.html', {
        'products': products,
        'title': 'All Training Programs'
    })