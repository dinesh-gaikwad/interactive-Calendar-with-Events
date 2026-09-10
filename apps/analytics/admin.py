from django.contrib import admin
from .models import SalesAnalytics, ProductAnalytics, SellerAnalytics

@admin.register(SalesAnalytics)
class SalesAnalyticsAdmin(admin.ModelAdmin):
    list_display = ('date','total_orders','total_revenue','total_commission_10_percent','total_seller_earning_90_percent','conversion_rate')
    ordering = ('-date',)

@admin.register(ProductAnalytics)
class ProductAnalyticsAdmin(admin.ModelAdmin):
    list_display = ('product','views','cart_adds','purchases','conversion_rate','revenue_generated','commission_generated')

@admin.register(SellerAnalytics)
class SellerAnalyticsAdmin(admin.ModelAdmin):
    list_display = ('seller','total_products','total_orders','total_revenue','total_earning_90_percent','total_commission_paid_10_percent','avg_rating')
