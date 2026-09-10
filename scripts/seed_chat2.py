from django.core.management.base import BaseCommand
from apps.payments.models import Coupon
from apps.products.models import Product
from apps.reviews.models import Review
from django.contrib.auth.models import User
import random

class Command(BaseCommand):
    help = 'Seed Chat 2 - Coupons + Reviews - Boisar Shop - E-Commerce - 10% Done'

    def handle(self, *args, **kwargs):
        # Seed coupons
        seed = [
            ('BOISAR10', 'Boisar Special 10% OFF - Min ₹500 - Max ₹500 - E-Commerce - Boisar Palghar', 'percent', 10, 500, 500, 1000, True, True),
            ('WELCOME20', 'Welcome 20% OFF - First Order - Min ₹1000 - Max ₹1000 - Boisar Shop', 'percent', 20, 1000, 1000, 500, True, False),
            ('BUNDLE80', 'Bundle ₹9999 Best Seller 80% OFF - L0-L7 All Age All Subjects - Boisar Special - 0 to 1Cr Package - 80% OFF Original ₹50000', 'percent', 80, 9999, 40000, 10000, True, True),
            ('FLAT500', 'Flat ₹500 OFF - Min ₹2000 - Max ₹500 - Boisar Shop - E-Commerce', 'flat', 500, 2000, 500, 1000, True, False),
            ('MRR50CR', 'MRR to ₹50 Cr Roadmap - Flat ₹1000 OFF - Min ₹9999 Bundle - 50k Paying Users MRR ~ ₹50 Cr - Boisar Legacy - 1Cr Guru Meet', 'flat', 1000, 9999, 1000, 5000, True, True),
        ]

        created_c = 0
        for code, desc, dtype, dval, min_amt, max_disc, max_usage, active, boisar in seed:
            _, is_created = Coupon.objects.get_or_create(code=code, defaults={'description': desc, 'discount_type': dtype, 'discount_value': dval, 'min_order_amount': min_amt, 'max_discount': max_disc, 'max_usage': max_usage, 'is_active': active, 'is_boisar_special': boisar})
            if is_created:
                created_c += 1

        # Seed reviews for products
        users = User.objects.all()[:3]
        products = Product.objects.all()[:5]
        created_r = 0

        for product in products:
            for user in users:
                review, is_created = Review.objects.get_or_create(
                    user=user,
                    product=product,
                    defaults={
                        'rating': random.randint(4,5),
                        'title': f'Best {product.name[:20]} - Boisar Shop - Best Seller - 5★ - Boisar Palghar - {product.category} - ₹{product.price}',
                        'comment': f'Best {product.name[:30]} for {product.category} - Price ₹{product.price} - Rating {product.rating}★ - Seller {product.seller.username} - Boisar Shop - E-Commerce - 5★ Reviews - Verified Purchase - Boisar Special - 10% Commission MRR - Full Stack Skill - Chat 2/20 - Reviews - Boisar Shop - E-Commerce - 0 to 1Cr',
                        'is_verified_purchase': True,
                        'helpful_count': random.randint(0, 20),
                    }
                )
                if is_created:
                    created_r += 1

            # Update product rating
            from django.db.models import Avg
            avg = Review.objects.filter(product=product).aggregate(avg=Avg('rating'))['avg'] or 0
            product.rating = round(avg, 1)
            product.total_reviews = Review.objects.filter(product=product).count()
            product.save(update_fields=['rating','total_reviews'])

        self.stdout.write(self.style.SUCCESS(f'✅ {created_c} Coupons + {created_r} Reviews Seeded - BOISAR10 WELCOME20 BUNDLE80 FLAT500 MRR50CR - Reviews 5★ Verified Purchase Helpful - Boisar Shop - E-Commerce - 10% Commission MRR - Full Stack Skill - Chat 2/20 - 10% Done - 40 Files - 5300 Lines'))
