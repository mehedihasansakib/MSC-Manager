from django.db import models

# Create your models here.
class Customer(models.Model):
     name=models.CharField(max_length=100, null=True)
     phone=models.CharField(max_length=100)
     email=models.EmailField(max_length=100)
     created_at=models.DateTimeField(auto_now_add=True, null=True)
     
     
     def __str__(self):
         return self.name
     
class Tag(models.Model):
     name=models.CharField(max_length=100, null=True)
     
     def __str__(self):
         return self.name

# =====================
# PRODUCT MODEL
# =====================
class Product(models.Model):
    STATUS_CHOICES = [
        ('Indore', 'Indore'),
        ('Outdore', 'Outdore'),
    ]
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=100, choices=STATUS_CHOICES, default='Indore')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    tag=models.ManyToManyField(Tag, blank=True)

    def __str__(self):
        return self.name


# =====================
# ORDER MODEL
# =====================
class Order(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    customer_name = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    quantity = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    order_date = models.DateTimeField(auto_now_add=True)
    

    def __str__(self):
        return f"Order #{self.id} - {self.customer_name}"