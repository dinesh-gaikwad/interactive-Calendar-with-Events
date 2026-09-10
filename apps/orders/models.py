import uuid
from django.db import models
from django.contrib.auth.models import User

ORDER_STATUS = [
    ('pending', 'Pending - Payment Pending - Boisar Shop - Razorpay'),
    ('paid', 'Paid - Razorpay Success - Boisar Palghar - 10% Commission MRR'),
    ('shipped', 'Shipped - Seller Shipped - Boisar - E-Commerce'),
    ('delivered', 'Delivered - Buyer Received - Boisar Shop - 0 to 1Cr'),
    ('cancelled', 'Cancelled - Boisar Shop'),
    ('refunded', 'Refunded - Boisar Shop - Razorpay Refund'),
]

class Order(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders_boisar')
    order_number = models.CharField(max_length=20, unique=True, blank=True)
    total_amount = models.IntegerField(default=0)
    commission_amount = models.IntegerField(default=0)
    seller_amount = models.IntegerField(default=0)
    status = models.CharField(max_length=20, choices=ORDER_STATUS, default='pending')
    shipping_address = models.TextField(blank=True)
    payment_id = models.CharField(max_length=100, blank=True)
    razorpay_order_id = models.CharField(max_length=100, blank=True)
    razorpay_payment_id = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.order_number:
            self.order_number = f"BHARAT-SHOP-{uuid.uuid4().hex[:6].upper()}-BOISAR-{self.user.id % 10000 if self.user.id else 1234}-1CR"
        self.commission_amount = int(self.total_amount * 0.1)
        self.seller_amount = self.total_amount - self.commission_amount
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Order {self.order_number} - User {self.user.username} - Total ₹{self.total_amount} Commission 10% ₹{self.commission_amount} Seller 90% ₹{self.seller_amount} - Status {self.status} - Boisar Shop - E-Commerce - MRR"

class OrderItem(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items_boisar')
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE, related_name='order_items_boisar')
    seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name='seller_order_items_boisar')
    quantity = models.IntegerField(default=1)
    price = models.IntegerField(default=0)
    total_price = models.IntegerField(default=0)

    def __str__(self):
        return f"OrderItem Order {self.order.order_number} - Product {self.product.name[:20]} - Qty {self.quantity} - Price ₹{self.price} Total ₹{self.total_price} - Seller {self.seller.username} - Boisar Shop - 10% Commission"
