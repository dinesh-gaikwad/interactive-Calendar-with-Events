import uuid
from django.db import models
from django.contrib.auth.models import User

PAYMENT_STATUS = [
    ('created', 'Created - Razorpay Order Created - Boisar Shop - 10% Commission'),
    ('attempted', 'Attempted - User Attempted - Boisar Palghar - E-Commerce'),
    ('paid', 'Paid - Razorpay Success - Boisar Shop - MRR ₹199 Lifetime + 10% Commission + Bundle ₹9999'),
    ('failed', 'Failed - Razorpay Failed - Boisar Shop - Retry'),
    ('refunded', 'Refunded - Razorpay Refund - Boisar Shop - Full Stack Skill'),
]

class Payment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='payments_boisar_shop')
    order = models.ForeignKey('orders.Order', on_delete=models.CASCADE, related_name='payments_boisar', null=True)
    razorpay_order_id = models.CharField(max_length=100, blank=True)
    razorpay_payment_id = models.CharField(max_length=100, blank=True)
    razorpay_signature = models.CharField(max_length=200, blank=True)
    amount = models.IntegerField(default=0)
    commission_amount = models.IntegerField(default=0)
    seller_amount = models.IntegerField(default=0)
    status = models.CharField(max_length=20, choices=PAYMENT_STATUS, default='created')
    method = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.commission_amount = int(self.amount * 0.1)
        self.seller_amount = self.amount - self.commission_amount
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Payment {self.razorpay_order_id[:10]} - User {self.user.username} - Amount ₹{self.amount} Commission 10% ₹{self.commission_amount} Seller 90% ₹{self.seller_amount} - Status {self.status} - Boisar Shop - Razorpay - MRR"

class Coupon(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=30, unique=True)
    description = models.TextField(blank=True)
    discount_type = models.CharField(max_length=20, choices=[('percent','Percent'),('flat','Flat')], default='percent')
    discount_value = models.IntegerField(default=10)
    min_order_amount = models.IntegerField(default=500)
    max_discount = models.IntegerField(default=500)
    total_used = models.IntegerField(default=0)
    max_usage = models.IntegerField(default=1000)
    is_active = models.BooleanField(default=True)
    is_boisar_special = models.BooleanField(default=False)
    valid_from = models.DateTimeField(auto_now_add=True)
    valid_to = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Coupon {self.code} - {self.discount_type} {self.discount_value} - Min ₹{self.min_order_amount} Max ₹{self.max_discount} - Used {self.total_used}/{self.max_usage} - Active {self.is_active} - Boisar Shop - E-Commerce - Bundle ₹9999 Best Seller"

class AppliedCoupon(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='applied_coupons_boisar')
    coupon = models.ForeignKey(Coupon, on_delete=models.CASCADE, related_name='applied_boisar')
    order = models.ForeignKey('orders.Order', on_delete=models.CASCADE, related_name='applied_coupon_boisar', null=True)
    discount_amount = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Applied Coupon {self.coupon.code} - User {self.user.username} - Discount ₹{self.discount_amount} - Order {self.order.order_number if self.order else 'No order yet - Cart'} - Boisar Shop"
