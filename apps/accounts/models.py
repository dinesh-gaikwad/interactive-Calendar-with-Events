import uuid
from django.db import models
from django.contrib.auth.models import User

USER_TYPES = [
    ('buyer', 'Buyer - Shopping E-Commerce - Boisar Palghar - 0 to 1Cr'),
    ('seller', 'Seller - Sell Products - Earn 90% - 10% Commission Platform - Boisar'),
    ('admin', 'Admin - Full Access - User Product Order Seller Payment MRR - Boisar'),
]

class UserProfile(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='shop_profile_boisar')
    user_type = models.CharField(max_length=20, choices=USER_TYPES, default='buyer')
    phone = models.CharField(max_length=15, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True)
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, default='Boisar')
    pincode = models.CharField(max_length=10, default='401501')
    is_premium = models.BooleanField(default=False)
    is_verified_seller = models.BooleanField(default=False)
    total_orders = models.IntegerField(default=0)
    total_spent = models.IntegerField(default=0)
    wallet_balance = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.user_type} - Premium {self.is_premium} - Seller {self.is_verified_seller} - Orders {self.total_orders} - Spent ₹{self.total_spent} - Boisar Shop"
