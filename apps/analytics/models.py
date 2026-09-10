import uuid
from django.db import models
from django.contrib.auth.models import User

class SalesAnalytics(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    date = models.DateField(auto_now_add=True)
    total_orders = models.IntegerField(default=0)
    total_revenue = models.IntegerField(default=0)
    total_commission_10_percent = models.IntegerField(default=0)
    total_seller_earning_90_percent = models.IntegerField(default=0)
    total_users = models.IntegerField(default=0)
    total_products = models.IntegerField(default=0)
    total_sellers = models.IntegerField(default=0)
    avg_order_value = models.IntegerField(default=0)
    conversion_rate = models.FloatField(default=0.0)

    def __str__(self):
        return f"Sales Analytics {self.date} - Orders {self.total_orders} - Revenue ₹{self.total_revenue} - Commission 10% ₹{self.total_commission_10_percent} - Seller 90% ₹{self.total_seller_earning_90_percent} - Users {self.total_users} - Products {self.total_products} - Sellers {self.total_sellers} - AOV ₹{self.avg_order_value} - Conversion {self.conversion_rate}% - Boisar Shop - MRR - E-Commerce - 0 to 1Cr - Analytics"

class ProductAnalytics(models.Model):
    product = models.OneToOneField('products.Product', on_delete=models.CASCADE, related_name='sales_analytics_boisar')
    views = models.IntegerField(default=0)
    cart_adds = models.IntegerField(default=0)
    wishlist_adds = models.IntegerField(default=0)
    purchases = models.IntegerField(default=0)
    conversion_rate = models.FloatField(default=0.0)
    revenue_generated = models.IntegerField(default=0)
    commission_generated = models.IntegerField(default=0)

    def __str__(self):
        return f"Product Analytics {self.product.name[:30]} - Views {self.views} - Cart {self.cart_adds} - Wishlist {self.wishlist_adds} - Purchases {self.purchases} - Conversion {self.conversion_rate}% - Revenue ₹{self.revenue_generated} - Commission ₹{self.commission_generated} - Boisar Shop - Product Analytics - 10% Commission MRR"

class SellerAnalytics(models.Model):
    seller = models.OneToOneField(User, on_delete=models.CASCADE, related_name='seller_analytics_boisar_shop')
    total_products = models.IntegerField(default=0)
    total_orders = models.IntegerField(default=0)
    total_revenue = models.IntegerField(default=0)
    total_earning_90_percent = models.IntegerField(default=0)
    total_commission_paid_10_percent = models.IntegerField(default=0)
    avg_rating = models.FloatField(default=0.0)
    total_reviews = models.IntegerField(default=0)

    def __str__(self):
        return f"Seller Analytics Seller {self.seller.username} - Products {self.total_products} - Orders {self.total_orders} - Revenue ₹{self.total_revenue} - Earning 90% ₹{self.total_earning_90_percent} - Commission Paid 10% ₹{self.total_commission_paid_10_percent} - Rating {self.avg_rating}★ - Reviews {self.total_reviews} - Boisar Shop - Seller Analytics - Earn 90% - 0 to 1Cr - MRR"
