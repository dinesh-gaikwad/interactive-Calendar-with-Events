import uuid
from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

CATEGORIES = [
    ('electronics', 'Electronics - Laptop Mobile - Boisar MIDC - 10% Commission'),
    ('fashion', 'Fashion - T-Shirt Hoodie - Boisar Palghar - MRR'),
    ('books', 'Books - DSA Book 500Q ₹1000 Best Seller MERN Book 5 Projects ₹1500 - Boisar - Best Seller'),
    ('kits', 'Kits - Arduino Raspberry Pi - Boisar MIDC - 10% Commission'),
    ('courses_bundle', 'Courses Bundle - Lifetime ₹9999 Best Seller 80% OFF L0-L7 All Subjects - Boisar Special'),
    ('merch', 'Merch - Bharat Shiksha Merch - Hoodie Cap - Boisar Legacy'),
    ('home', 'Home & Kitchen - Boisar Palghar - E-Commerce'),
]

class Product(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name='products_boisar')
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    category = models.CharField(max_length=30, choices=CATEGORIES, default='books')
    description = models.TextField()
    price = models.IntegerField(default=1000)
    original_price = models.IntegerField(default=1500)
    discount_percent = models.IntegerField(default=33)
    stock = models.IntegerField(default=100)
    sold_count = models.IntegerField(default=0)
    rating = models.FloatField(default=4.5)
    total_reviews = models.IntegerField(default=0)
    image = models.ImageField(upload_to='products/', blank=True)
    images = models.JSONField(default=list)
    specifications = models.JSONField(default=dict)
    is_featured = models.BooleanField(default=False)
    is_boisar_special = models.BooleanField(default=False)
    is_best_seller = models.BooleanField(default=False)
    commission_percent = models.IntegerField(default=10)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name) + f"-{uuid.uuid4().hex[:6]}-boisar-shop"
        self.discount_percent = int((1 - self.price / self.original_price) * 100) if self.original_price else 0
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name[:40]} - {self.category} - ₹{self.price} (₹{self.original_price} {self.discount_percent}% off) - Stock {self.stock} - Sold {self.sold_count} - Rating {self.rating} - Seller {self.seller.username} - Boisar Shop - 10% Commission MRR"

class ProductVariant(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='variants_boisar')
    name = models.CharField(max_length=100)
    value = models.CharField(max_length=100)
    price_extra = models.IntegerField(default=0)
    stock = models.IntegerField(default=50)

    def __str__(self):
        return f"Variant {self.product.name[:20]} - {self.name} {self.value} - Price Extra ₹{self.price_extra} - Stock {self.stock} - Boisar Shop"
