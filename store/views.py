from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from rest_framework import viewsets, permissions
from .models import Product
from .serializers import ProductSerializer

# API Views
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAdminUser]

# Frontend Views
def home(request):
    products = Product.objects.all()
    return render(request, 'store/product_list.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'store/product_detail.html', {'product': product})

def add_to_cart(request, product_id):
    if request.method == 'POST':
        size = request.POST.get('size')
        color = request.POST.get('color')
        
        # Create a unique key for the cart item
        cart_key = f"{product_id}-{size}-{color}"
        
        cart = request.session.get('cart', {})
        
        if cart_key in cart:
            cart[cart_key] += 1
        else:
            cart[cart_key] = 1
        
        request.session['cart'] = cart
        return redirect('view_cart')
    return redirect('product_detail', pk=product_id)

def view_cart(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total_price = 0
    
    for key, quantity in cart.items():
        # Parse the key
        try:
            p_id, size, color = key.split('-')
            product = Product.objects.get(id=p_id)
            total = product.price * quantity
            total_price += total
            
            cart_items.append({
                'product': product,
                'quantity': quantity,
                'size': size,
                'color': color,
                'total': total,
                'key': key  # Needed for removal
            })
        except (ValueError, Product.DoesNotExist):
            continue
    
    return render(request, 'store/cart.html', {'cart_items': cart_items, 'total_price': total_price})

def remove_from_cart(request, product_id):
    # This view accepts the full cart key as 'product_id' parameter
    # URL pattern needs to handle the string key
    cart_key = str(product_id) 
    
    cart = request.session.get('cart', {})
    
    if cart_key in cart:
        del cart[cart_key]
        request.session['cart'] = cart
        
    return redirect('view_cart')

def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return render(request, 'store/register.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return render(request, 'store/register.html')
            
        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        return redirect('home')
        
    return render(request, 'store/register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')
            return render(request, 'store/login.html')
            
    return render(request, 'store/login.html')

def logout_view(request):
    logout(request)
    return redirect('home')
