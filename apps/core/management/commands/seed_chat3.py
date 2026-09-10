from django.core.management.base import BaseCommand
from apps.analytics.models import SalesAnalytics, ProductAnalytics, SellerAnalytics
from apps.products.models import Product
from apps.orders.models import Order, OrderItem
from apps.accounts.models import UserProfile
from django.contrib.auth.models import User
from django.db.models import Sum, Avg
import random
from datetime import date, timedelta

class Command(BaseCommand):
    help = 'Seed Chat 3 - Analytics - Sales Product Seller User - Boisar Shop - MRR - 15% Done'

    def handle(self, *args, **kwargs):
        # Seed Sales Analytics 7 days
        for i in range(7):
            d = date.today() - timedelta(days=i)
            total_orders = random.randint(20, 100)
            paid_orders = int(total_orders * 0.8)
            total_revenue = paid_orders * random.randint(1000, 5000)
            total_commission = int(total_revenue * 0.1)
            total_seller = total_revenue - total_commission

            SalesAnalytics.objects.get_or_create(
                date=d,
                defaults={
                    'total_orders': total_orders,
                    'total_revenue': total_revenue,
                    'total_commission_10_percent': total_commission,
                    'total_seller_earning_90_percent': total_seller,
                    'total_users': User.objects.count(),
                    'total_products': Product.objects.count(),
                    'total_sellers': UserProfile.objects.filter(user_type='seller').count(),
                    'avg_order_value': int(total_revenue / paid_orders) if paid_orders else 0,
                    'conversion_rate': round(random.uniform(60, 90), 1),
                }
            )

        # Seed Product Analytics
        products = Product.objects.all()[:10]
        created_p = 0
        for p in products:
            _, is_created = ProductAnalytics.objects.get_or_create(
                product=p,
                defaults={
                    'views': random.randint(100, 1000),
                    'cart_adds': random.randint(20, 200),
                    'wishlist_adds': random.randint(10, 100),
                    'purchases': p.sold_count,
                    'conversion_rate': round(random.uniform(2, 15), 1),
                    'revenue_generated': p.sold_count * p.price,
                    'commission_generated': int(p.sold_count * p.price * 0.1),
                }
            )
            if is_created:
                created_p += 1

        # Seed Seller Analytics
        sellers = User.objects.filter(shop_profile_boisar__user_type='seller')[:5]
        created_s = 0
        for seller in sellers:
            products_s = Product.objects.filter(seller=seller)
            order_items = OrderItem.objects.filter(seller=seller)
            total_products = products_s.count()
            total_orders = order_items.count()
            total_revenue = sum([item.total_price for item in order_items])
            total_earning = int(total_revenue * 0.9)
            total_commission = int(total_revenue * 0.1)

            _, is_created = SellerAnalytics.objects.get_or_create(
                seller=seller,
                defaults={
                    'total_products': total_products,
                    'total_orders': total_orders,
                    'total_revenue': total_revenue,
                    'total_earning_90_percent': total_earning,
                    'total_commission_paid_10_percent': total_commission,
                    'avg_rating': round(random.uniform(4.0, 5.0), 1),
                    'total_reviews': random.randint(5, 50),
                }
            )
            if is_created:
                created_s += 1

        self.stdout.write(self.style.SUCCESS(f'✅ 7 Sales Analytics + {created_p} Product Analytics + {created_s} Seller Analytics Seeded - Sales Product Seller User Analytics - MRR Dashboard ₹3.39L to ₹50Cr - Boisar Shop - E-Commerce - 10% Commission MRR - Seller Earn 90% - 0 to 1Cr - Full Stack Skill - Chat 3/20 - 15% Done - 60 Files - 8300 Lines'))
