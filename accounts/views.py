from django.shortcuts import render, redirect
from .models import Product, Customer, Order, Tag
from .forms import OrderForm, ProductForm, CustomerForm, TagForm, UserForm
from django.forms import inlineformset_factory
from .filters import OrderFilter
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
# Create your views here.

def welcome(request):
    return render(request, 'welcome.html')

def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    else:
        if request.method=='POST':
            form=UserForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('login')
        else:
            form=UserForm()
        return render(request, 'register.html', {'form':form})

def login_page(request):
    if request.user.is_authenticated:
        return redirect('home')
    else:
        if request.method == 'POST':
            username = request.POST.get('username')
            password = request.POST.get('password')

            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                return render(request, 'login.html', {'error': 'username or password is incorrect'})

        return render(request, 'login.html')

def logout_page(request):
    logout(request)
    return redirect('welcome')

@login_required(login_url='welcome')
def home(request):
    customers = Customer.objects.all()
    products = Product.objects.all()
    orders = Order.objects.all().order_by('-order_date')[:5]
    
    context = {
        'customers': customers,
        'products': products,
        'orders': orders,
        'total_customers': customers.count(),
        'total_products': products.count(),
        'total_orders': Order.objects.count(),
        'pending_orders': Order.objects.filter(status='Pending').count(),
    }
    return render(request, 'home.html', context)

@login_required(login_url='welcome')
def product(request):
    products=Product.objects.all() 
    return render(request, 'product.html', {'products':products})


def about(request):
    return render(request, 'about.html')

@login_required(login_url='welcome')
def customer(request):
    customers = Customer.objects.all()
    context = {
        'customers': customers,
        'total_customers': customers.count(),
    }
    return render(request, 'customer.html', context)

@login_required(login_url='welcome')
def customer_details(request, pk):
    customer = Customer.objects.get(id=pk)
    orders = customer.order_set.all().order_by('-order_date')
    order_filter=OrderFilter()
    
    # Calculate total spent and average order value
    total_spent = sum(order.product.price for order in orders)
    avg_order_value = total_spent / orders.count() if orders.count() > 0 else 0
    
    context = {
        'customer': customer,
        'orders': orders,
        'total_orders': orders.count(),
        'pending_orders': orders.filter(status='Pending').count(),
        'completed_orders': orders.filter(status='Completed').count(),
        'cancelled_orders': orders.filter(status='Cancelled').count(),
        'total_spent': total_spent,
        'avg_order_value': avg_order_value,
        'order_filter':order_filter
    }
    return render(request, 'customer_details.html', context)


@login_required(login_url='welcome')
def orders(request):
    all_orders = Order.objects.all().order_by('-order_date')
    order_filter = OrderFilter(request.GET, queryset=all_orders)
    filtered_orders = order_filter.qs
    context = {
        'orders': filtered_orders,
        'order_filter': order_filter,
        'total_orders': filtered_orders.count(),
        'pending_orders': filtered_orders.filter(status='Pending').count(),
        'completed_orders': filtered_orders.filter(status='Completed').count(),
        'cancelled_orders': filtered_orders.filter(status='Cancelled').count(),
    }
    return render(request, 'orders.html', context)

@login_required(login_url='welcome')
def order_details(request, pk):
    order=Order.objects.get(id=pk)
    return render(request, 'order_details.html', {'order':order})


@login_required(login_url='welcome')
def create_order(request, pk):
    customer = Customer.objects.get(id=pk)
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.customer_name = customer  # Set the customer for this order
            order.save()
            return redirect('customer_details', pk=customer.id)
    else:
        form = OrderForm(initial={'customer_name': customer.id})  # Pre-fill customer

    return render(request, 'order_form.html', {'form': form, 'customer': customer})


@login_required(login_url='welcome')
def update_order(request, pk):
    order=Order.objects.get(id=pk)
    if request.method=='POST':
        form=OrderForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            return redirect('order_details', pk=order.id)
    else:
        form=OrderForm(instance=order)
        
    return render(request, 'order_form.html', {'form':form})


@login_required(login_url='welcome')
def delete_order(request, pk):
    order=Order.objects.get(id=pk)
    if request.method=='POST':
        order.delete()
        return redirect('orders')
    return render(request, 'delete_order.html', {'order':order})


        
    


