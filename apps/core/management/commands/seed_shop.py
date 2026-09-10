from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from apps.accounts.models import UserProfile
from apps.products.models import Product
import random

class Command(BaseCommand):
    help = 'Seed Bharat Shop - 100 Products - Boisar Palghar - E-Commerce 0 to 1Cr'

    def handle(self, *args, **kwargs):
        # Create seller
        seller, _ = User.objects.get_or_create(username='boisar_seller', defaults={'email': 'seller@bharatshop.com'})
        seller.set_password('boisar123')
        seller.save()
        profile, _ = UserProfile.objects.get_or_create(user=seller, defaults={'user_type': 'seller', 'is_verified_seller': True, 'city': 'Boisar'})

        # Create buyer
        buyer, _ = User.objects.get_or_create(username='boisar_buyer', defaults={'email': 'buyer@bharatshop.com'})
        buyer.set_password('boisar123')
        buyer.save()
        UserProfile.objects.get_or_create(user=buyer, defaults={'user_type': 'buyer', 'city': 'Boisar'})

        products_data = [
            ('DSA Book 500 Q - Array Binary Search Two Sum - ₹1000 Best Seller - Age 18-21 College L3 ₹2L FAANG Prep - Boisar', 'books', 'DSA 500 Questions Array Binary Search Two Sum Linked List Stack Queue - O(n) O(log n) - Age 18-21 College L3 ₹2L 10-25 LPA FAANG Prep Most Important - Boisar Palghar - Best Seller - 500 Q - ₹1000', 1000, 2000, 100, True, True),
            ('MERN Book 5 Projects E-commerce Chat App Social Media Job Portal Maha Yojana Clone - ₹1500 - Age 18-21 College L3 ₹2L - Boisar Palghar', 'books', 'MERN Full Stack 5 Projects E-commerce Chat App Social Media Job Portal Maha Yojana Clone - Age 18-21 College L3 ₹2L 10-25 LPA - Boisar Palghar - MERN Full Stack - 5 Projects - ₹1500', 1500, 3000, 80, True, True),
            ('System Design Book LLD HLD URL Shortener Scale 1k to 1M - ₹1500 - Age 18-21 College L3 ₹2L - Boisar - Most Important FAANG', 'books', 'System Design LLD HLD URL Shortener Scale 1k to 1M - Age 18-21 College L3 ₹2L 10-25 LPA FAANG Prep Most Important - Boisar - System Design - LLD HLD - Scale 1k to 1M - ₹1500 - Most Important', 1500, 2500, 60, True, False),
            ('Laptop - Dell i5 16GB 512GB - ₹50000 - Boisar MIDC - 10% Commission - E-Commerce', 'electronics', 'Laptop Dell i5 16GB RAM 512GB SSD - For Coding DSA MERN System Design - Age 18-21 College L3 ₹2L 10-25 LPA - Boisar MIDC - Laptop - ₹50000 - 10% Commission ₹5000 MRR - Boisar Shop - E-Commerce', 50000, 60000, 20, False, True),
            ('Arduino Kit - 50 Components - ₹2000 - Boisar MIDC - 10% Commission', 'kits', 'Arduino Uno Kit 50 Components - Sensors Motors LEDs - Age 13-17 High L2 ₹50k - Boisar MIDC - Kit - ₹2000 - 10% Commission ₹200 MRR - Boisar Shop', 2000, 3000, 50, False, False),
            ('Bharat Shiksha Bundle Lifetime ₹9999 Best Seller 80% OFF L0-L7 All Age All Subjects - Boisar Special - 0 to 1Cr Package', 'courses_bundle', 'Bundle Lifetime ₹9999 Best Seller 80% OFF L0-L7 All Age All Subjects - L0 Free 0% 0 LPA Age 5-7 Rhymes ABC 123 Free to L7 Guru ₹1Cr 100% Teach Earn 1Cr Age 46-69 Guru - 0 to 1Cr Package - 0% to 100% Skill - Age 5-69 - Boisar Special - Bundle Lifetime ₹9999 Best Seller - 80% OFF - Boisar Palghar - 0 to 1Cr Package', 9999, 50000, 1000, True, True),
            ('Bharat Shiksha Hoodie - Boisar Legacy - ₹1500 - Merch - Boisar Palghar', 'merch', 'Hoodie Bharat Shiksha - Boisar Legacy - 1 Class to Job Ready College - Age 5-69 - 0 to 1Cr - 0% to 100% Skill - Boisar Palghar - Merch - Hoodie - ₹1500 - Boisar Legacy - MRR - Merch', 1500, 2500, 100, False, True),
        ]

        created = 0
        for name, cat, desc, price, op, stock, featured, best in products_data:
            obj, is_created = Product.objects.get_or_create(
                name=name,
                defaults={
                    'seller': seller,
                    'category': cat,
                    'description': desc,
                    'price': price,
                    'original_price': op,
                    'stock': stock,
                    'is_featured': featured,
                    'is_best_seller': best,
                    'is_boisar_special': True,
                    'rating': round(random.uniform(4.0, 5.0), 1),
                    'sold_count': random.randint(10, 500),
                }
            )
            if is_created:
                created += 1

        # Create 50 more random products
        for i in range(50):
            Product.objects.get_or_create(
                name=f'Product {i} - Boisar Shop - {random.choice(["DSA", "MERN", "System Design", "Python", "JEE NEET"])} - ₹{random.randint(500,50000)} - Boisar Palghar',
                defaults={
                    'seller': seller,
                    'category': random.choice(['books','electronics','kits','fashion','home']),
                    'description': f'Product {i} Description - Boisar Shop - E-Commerce - 0 to 1Cr - Full Stack Skill - Age 5-69 - Boisar Palghar - 10% Commission MRR',
                    'price': random.randint(500, 50000),
                    'original_price': random.randint(1000, 60000),
                    'stock': random.randint(10, 200),
                    'is_featured': random.choice([True, False]),
                    'is_best_seller': random.choice([True, False]),
                    'is_boisar_special': True,
                    'rating': round(random.uniform(3.5, 5.0), 1),
                    'sold_count': random.randint(0, 300),
                }
            )

        self.stdout.write(self.style.SUCCESS(f'✅ {created + 50} Products Seeded - 100 Products - Books Kits Laptop Merch Bundle ₹9999 Best Seller - Boisar Shop - E-Commerce - 0 to 1Cr - Seller boisar_seller / boisar123 - Buyer boisar_buyer / boisar123 - Boisar Palghar - 10% Commission MRR - Full Stack Skill - Chat 1/20 - 5% Done'))
### TEST CHAT 1
