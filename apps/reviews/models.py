import uuid
from django.db import models
from django.contrib.auth.models import User

class Review(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews_boisar_shop')
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE, related_name='reviews_boisar')
    order = models.ForeignKey('orders.Order', on_delete=models.CASCADE, related_name='reviews_boisar', null=True, blank=True)
    rating = models.IntegerField(default=5)
    title = models.CharField(max_length=200, blank=True)
    comment = models.TextField(blank=True)
    images = models.JSONField(default=list, blank=True)
    is_verified_purchase = models.BooleanField(default=False)
    helpful_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user','product')

    def __str__(self):
        return f"Review User {self.user.username} - Product {self.product.name[:20]} - Rating {self.rating}★ - Verified {self.is_verified_purchase} - Helpful {self.helpful_count} - Boisar Shop - E-Commerce - 5★ Reviews"

class ReviewHelpful(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='helpful_reviews_boisar')
    review = models.ForeignKey(Review, on_delete=models.CASCADE, related_name='helpful_boisar')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user','review')

    def __str__(self):
        return f"Helpful User {self.user.username} - Review {str(self.review.id)[:6]} - Product {self.review.product.name[:20]} - Boisar Shop"
