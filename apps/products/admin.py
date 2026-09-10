from django.contrib import admin
from .models import Product, ProductVariant

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name','category','price','original_price','discount_percent','stock','sold_count','rating','seller','is_best_seller','is_boisar_special')
    list_filter = ('category','is_best_seller','is_featured','is_boisar_special')
    search_fields = ('name','seller__username')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(ProductVariant)
class ProductVariantAdmin(admin.ModelAdmin):
    list_display = ('product','name','value','price_extra','stock')
