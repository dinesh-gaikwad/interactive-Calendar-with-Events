import uuid
from django.db import models
from django.contrib.auth.models import User

class Cart(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cart_items_boisar')
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE, related_name='cart_items_boisar')
    quantity = models.IntegerField(default=1)
    variant_data = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user','product')

    def __str__(self):
        return f"Cart User {self.user.username} - Product {self.product.name[:20]} - Qty {self.quantity} - Boisar Shop - Cart - 10% Commission MRR"

    @property
    def total_price(self):
        extra = self.variant_data.get('price_extra', 0)
        return (self.product.price + extra) * self.quantity

class Wishlist(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='wishlist_boisar')
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE, related_name='wishlist_items_boisar')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user','product')

    def __str__(self):
        return f"Wishlist User {self.user.username} - Product {self.product.name[:20]} - Boisar Shop"
