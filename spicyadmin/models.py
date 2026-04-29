from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal
import uuid

class UserProfile(models.Model):
    """User profile with contact information"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        app_label = 'spicyadmin'
    
    def __str__(self):
        return f"Profile for {self.user.email}"


class MenuItem(models.Model):
    """Restaurant menu items"""
    CATEGORY_CHOICES = [
        ('appetizers', 'Appetizers'),
        ('sweets', 'Sweet Dishes'),
        ('rice', 'Rice Dishes'),
        ('mains', 'Main Courses'),
        ('desserts', 'Desserts'),
        ('drinks', 'Drinks'),
    ]
    
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    image = models.ImageField(upload_to='menu_images/', blank=True, null=True)
    spicy_level = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        default=1
    )
    available = models.BooleanField(default=True)
    ingredients = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        app_label = 'spicyadmin'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name


class OrderItem(models.Model):
    """Individual items in an order"""
    id = models.BigAutoField(primary_key=True)
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE, related_name='order_items')
    quantity = models.PositiveIntegerField(default=1)
    price_at_purchase = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        app_label = 'spicyadmin'
    
    def __str__(self):
        return f"{self.quantity} x {self.menu_item.name}"
    
    def get_subtotal(self):
        return self.price_at_purchase * self.quantity


class Order(models.Model):
    """Customer orders"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('preparing', 'Preparing'),
        ('ready', 'Ready for Pickup'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    PAYMENT_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('failed', 'Failed'),
    ]
    
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders', null=True, blank=True)
    order_number = models.CharField(max_length=30, unique=True)
    items = models.ManyToManyField(OrderItem, related_name='orders')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='pending')
    delivery_address = models.TextField(blank=True)
    special_instructions = models.TextField(blank=True)
    transaction_id = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        app_label = 'spicyadmin'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Order {self.order_number}"
    
    def calculate_total(self):
        """Calculate total from order items"""
        total = sum(item.get_subtotal() for item in self.items.all())
        self.total_amount = total
        return total


class Reservation(models.Model):
    """Table reservations"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]
    
    OCCASION_CHOICES = [
        ('', 'None'),
        ('birthday', 'Birthday'),
        ('anniversary', 'Anniversary'),
        ('business', 'Business Dinner'),
        ('other', 'Other'),
    ]
    
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='reservations')
    reservation_number = models.CharField(max_length=30, unique=True)
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    date = models.DateField()
    time = models.TimeField()
    guests = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(50)])
    occasion = models.CharField(max_length=20, choices=OCCASION_CHOICES, blank=True)
    special_requests = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        app_label = 'spicyadmin'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Reservation {self.reservation_number} - {self.name}"

