from django.urls import path
from . import views

urlpatterns = [
    path('', views.welcome, name='welcome'),
    
    path('home/', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_page, name='logout'),
    
    path('about/', views.about, name='about'),
    path('customer/', views.customer, name='customer'),
    path('customer/<str:pk>/', views.customer_details, name='customer_details'),
    
    path('orders/', views.orders, name='orders'),
    path('order/<str:pk>/', views.order_details, name='order_details'),
    path('create_order/<str:pk>/', views.create_order, name='create_order'),
    path('update_order/<str:pk>/', views.update_order, name='update_order'),
    path('delete_order/<str:pk>/', views.delete_order, name='delete_order'),
    
    path('product/', views.product, name='product'),
]
