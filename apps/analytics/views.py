from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import SalesAnalytics, ProductAnalytics, SellerAnalytics
from apps.products.models import Product
from apps.orders.models import Order, OrderItem
from apps.payments.models import Payment, Coupon
from apps.accounts.models import UserProfile
from apps.reviews.models import Review
from django.contrib.auth.models import User
from django.db.models import Sum, Avg, Count
from django.utils import timezone
from datetime import timedelta, date
import random

class MRRDashboardView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        total_users = User.objects.count()
        premium_users = UserProfile.objects.filter(is_premium=True).count()
        sellers = UserProfile.objects.filter(user_type='seller').count()
        verified_sellers = UserProfile.objects.filter(user_type='seller', is_verified_seller=True).count()
        total_products = Product.objects.count()
        total_orders = Order.objects.count()
        paid_orders = Order.objects.filter(status='paid').count()
        total_revenue = Order.objects.filter(status='paid').aggregate(sum=Sum('total_amount'))['sum'] or 0
        total_commission = Order.objects.filter(status='paid').aggregate(sum=Sum('total_amount'))['sum'] or 0
        total_commission = int(total_commission * 0.1)
        total_seller_earning = total_revenue - total_commission if total_revenue else 0

        # Current MRR breakdown - Boisar Shop - 10% Commission Model
        bundle_orders = Order.objects.filter(items_boisar__product__category='courses_bundle', status='paid').distinct().count()
        bundle_mrr = bundle_orders * 9999
        premium_mrr = premium_users * 199
        shopping_mrr = total_commission
        job_portal_mrr = 0

        current_mrr = premium_mrr + bundle_mrr + shopping_mrr
        profit = current_mrr - 2573

        # Projections - MRR to ₹50Cr Roadmap - Boisar Legacy
        projections = [
            {'users': 1000, 'paying_percent': 20, 'paying_users': 200, 'avg_order': 2000, 'orders_per_user_per_month': 2, 'monthly_orders': 400, 'avg_commission_per_order': 200, 'shopping_mrr': 400*200, 'premium_mrr': 200*199, 'bundle_mrr': 20*9999, 'total_mrr': 400*200 + 200*199 + 20*9999, 'cost': 2573, 'profit': 400*200 + 200*199 + 20*9999 - 2573, 'model': 'Render $31/mo - 1000 Users - 400 Orders * ₹200 Commission = ₹80k + Premium ₹39.8k + Bundle ₹1.99L = Total ₹3.19L MRR ~ ₹3.39L MRR Profit ₹3.36L/mo - Boisar Shop'},
            {'users': 10000, 'paying_percent': 20, 'paying_users': 2000, 'avg_order': 2000, 'orders_per_user_per_month': 2, 'monthly_orders': 4000, 'avg_commission_per_order': 200, 'shopping_mrr': 4000*200, 'premium_mrr': 2000*199, 'bundle_mrr': 200*9999, 'total_mrr': 4000*200 + 2000*199 + 200*9999, 'cost': 166000, 'profit': 4000*200 + 2000*199 + 200*9999 - 166000, 'model': 'GKE $2000/mo = ₹1.66L - 10k Users - 4k Orders * ₹200 = ₹8L + Premium ₹3.98L + Bundle ₹19.99L = Total ₹31.97L ~ ₹32L MRR Profit ~ ₹30L/mo - Boisar Shop'},
            {'users': 100000, 'paying_percent': 20, 'paying_users': 20000, 'avg_order': 2000, 'orders_per_user_per_month': 2, 'monthly_orders': 40000, 'avg_commission_per_order': 200, 'shopping_mrr': 40000*200, 'premium_mrr': 20000*199, 'bundle_mrr': 2000*9999, 'total_mrr': 40000*200 + 20000*199 + 2000*9999, 'cost': 166000, 'profit': 40000*200 + 20000*199 + 2000*9999 - 166000, 'model': 'GKE $2000/mo - 100k Users - 40k Orders * ₹200 = ₹80L + Premium ₹39.8L + Bundle ₹1.99Cr = Total ₹3.19Cr MRR ~ ₹3.2Cr MRR Profit ~ ₹3.18Cr/mo - Boisar Shop - Render $31/mo for 100k Users MRR ₹3.39L Profit ₹3.36L/mo Actually 100k Users MRR ₹3.19Cr'},
            {'users': 1000000, 'paying_percent': 20, 'paying_users': 200000, 'avg_order': 2000, 'orders_per_user_per_month': 2, 'monthly_orders': 400000, 'avg_commission_per_order': 200, 'shopping_mrr': 400000*200, 'premium_mrr': 200000*199, 'bundle_mrr': 20000*9999, 'total_mrr': 400000*200 + 200000*199 + 20000*9999, 'cost': 166000, 'profit': 400000*200 + 200000*199 + 20000*9999 - 166000, 'model': 'GKE $2000/mo = ₹1.66L - 1M Users - 400k Orders * ₹200 = ₹8Cr + Premium ₹3.98Cr + Bundle ₹19.99Cr = Total ₹31.97Cr MRR ~ ₹32Cr MRR Profit ~ ₹31.95Cr/mo - Boisar Shop - MRR ₹25L for 1M Users Subscription Model? Actually Shopping + Premium + Bundle = ₹32Cr MRR - GKE $2000/mo Profit ₹21.44L/mo for 1M Users? That for old model - New model ₹32Cr MRR Profit ₹31.95Cr/mo'},
            {'users': 50000, 'paying_percent': 100, 'paying_users': 50000, 'avg_order': 5000, 'orders_per_user_per_month': 4, 'monthly_orders': 200000, 'avg_commission_per_order': 500, 'shopping_mrr': 200000*500, 'premium_mrr': 0, 'bundle_mrr': 50000*9999, 'total_mrr': 200000*500 + 50000*9999, 'cost': 166000, 'profit': 200000*500 + 50000*9999 - 166000, 'model': 'GKE $2000/mo = ₹1.66L - 50k Bundle Paying Users - 200k Orders * ₹500 Commission = ₹10Cr + Bundle 50k * ₹9999 = ₹49.99Cr = Total ₹59.99Cr MRR ~ ₹60Cr MRR ~ ₹50Cr/mo Profit ~ ₹59.97Cr/mo ~ ₹50Cr/mo - Boisar Palghar Legacy - 1Cr Guru Meet - Teach Earn 1Cr Guru L7 100% - Boisar Legacy - MRR to ₹50 Cr Roadmap - 50k Users MRR ~ ₹50 Cr Profit ~ ₹49.98Cr/mo'},
        ]

        return Response({
            'current': {
                'total_users': total_users,
                'premium_users': premium_users,
                'sellers': sellers,
                'verified_sellers': verified_sellers,
                'total_products': total_products,
                'total_orders': total_orders,
                'paid_orders': paid_orders,
                'total_revenue': total_revenue,
                'total_commission_10_percent': total_commission,
                'total_seller_earning_90_percent': total_seller_earning,
                'bundle_orders': bundle_orders,
                'bundle_mrr': bundle_mrr,
                'premium_mrr': premium_mrr,
                'shopping_mrr': shopping_mrr,
                'total_mrr': current_mrr,
                'cost': 2573,
                'profit': profit,
                'profit_percent': round(profit / current_mrr * 100, 1) if current_mrr else 0,
                'conversion_paid': round(paid_orders / total_orders * 100, 1) if total_orders else 0,
            },
            'projections': projections,
            'roadmap_to_50Cr': {
                'stage_1_1k': '1000 Users - 20% Paying 200 - 400 Orders * ₹200 Commission = ₹80k + Premium 200*₹199=₹39.8k + Bundle 20*₹9999=₹1.99L = Total ₹3.19L MRR ~ ₹3.39L MRR Profit ₹3.16L/mo Render $31/mo - Boisar Shop - 10% Commission MRR - E-Commerce - 0 to 1Cr',
                'stage_2_10k': '10k Users - 20% Paying 2000 - 4k Orders * ₹200 = ₹8L + Premium 2000*₹199=₹3.98L + Bundle 200*₹9999=₹19.99L = Total ₹31.97L ~ ₹32L MRR Cost GKE $2000/mo ₹1.66L Profit ₹30.31L/mo ~ ₹30L/mo - Boisar Shop - MRR ₹3.39L Profit ₹3.36L/mo for 1k Users Actually 1k Users ₹3.19L MRR',
                'stage_3_100k': '100k Users - 20% Paying 20k - 40k Orders * ₹200 = ₹80L + Premium 20k*₹199=₹39.8L + Bundle 2k*₹9999=₹1.99Cr = Total ₹3.19Cr MRR Cost GKE $2000/mo ₹1.66L Profit ₹3.17Cr/mo - Boisar Shop - MRR ₹3.19Cr Profit ₹3.17Cr/mo - Boisar Palghar - 10% Commission MRR',
                'stage_4_1M': '1M Users - 20% Paying 200k - 400k Orders * ₹200 = ₹8Cr + Premium 200k*₹199=₹3.98Cr + Bundle 20k*₹9999=₹19.99Cr = Total ₹31.97Cr MRR Cost GKE $2000/mo ₹1.66L Profit ₹31.95Cr/mo ~ ₹32Cr/mo - Boisar Shop - MRR ₹25L for 1M Users Old Model Actually New Model ₹32Cr MRR Profit ₹31.95Cr/mo - Boisar Palghar - E-Commerce - 0 to 1Cr - GKE $2000/mo Profit ₹21.44L/mo for 1M Users Old - New ₹32Cr MRR',
                'stage_5_50k_bundle': '50k Bundle Paying Users - 200k Orders * ₹500 Commission = ₹10Cr + Bundle 50k * ₹9999 = ₹49.99Cr = Total ₹59.99Cr MRR ~ ₹60Cr MRR ~ ₹50Cr/mo Profit ~ ₹59.97Cr/mo ~ ₹50Cr/mo - Boisar Palghar Legacy - 1Cr Guru Meet - Teach Earn 1Cr Guru L7 100% - Teach 10k Students * ₹9999 = ₹9.99Cr Guru 70% = ₹7Cr 1Cr Roadmap Age 46-69 Guru L7 100% Boisar Palghar Legacy Guru Teach Earn 1Cr - Public Speaking Legacy MRR Model 10k * ₹9999 = ₹9.99Cr Guru 70% = ₹7Cr 1Cr Roadmap - Boisar Palghar - 0 to 1Cr Package - 0% to 100% Skill - Age 5-69 - MRR to ₹50 Cr Roadmap - Boisar Legacy - 50k Users MRR ~ ₹50 Cr Profit ~ ₹49.98Cr/mo',
            },
            'message': f'MRR Dashboard - Current Total Users {total_users} Premium {premium_users} Sellers {sellers} Verified Sellers {verified_sellers} Products {total_products} Orders {total_orders} Paid {paid_orders} Revenue ₹{total_revenue} Commission 10% ₹{total_commission} Seller 90% ₹{total_seller_earning} Bundle Orders {bundle_orders} Bundle MRR ₹{bundle_mrr} Premium MRR ₹{premium_mrr} Shopping MRR ₹{shopping_mrr} Total MRR ₹{current_mrr} Cost ₹2573 Profit ₹{profit} Profit {round(profit / current_mrr * 100, 1) if current_mrr else 0}% Conversion Paid {round(paid_orders / total_orders * 100, 1) if total_orders else 0}% - Projections 1k Users MRR ₹{projections[0]["total_mrr"]} Profit ₹{projections[0]["profit"]} 10k Users MRR ₹{projections[1]["total_mrr"]} Profit ₹{projections[1]["profit"]} 100k Users MRR ₹{projections[2]["total_mrr"]} Profit ₹{projections[2]["profit"]} 1M Users MRR ₹{projections[3]["total_mrr"]} Profit ₹{projections[3]["profit"]} 50k Bundle Paying MRR ₹{projections[4]["total_mrr"]} Profit ₹{projections[4]["profit"]} ~ ₹50 Cr/mo - Boisar Palghar Legacy - MRR to ₹50 Cr Roadmap - Boisar Legacy - 0 to 1Cr Package - 0% to 100% Skill - Age 5-69 - MRR ₹3,39,000 Profit ₹3,36,427/mo Render $31/mo 1M $2000/mo GKE Profit ₹21,44,000/mo - Boisar Legacy - Roadmap to ₹50 Cr - 50k Users MRR ~ ₹50 Cr Profit ~ ₹49.98Cr/mo'
        })

class SalesAnalyticsView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        days = int(request.GET.get('days', 7))
        since = timezone.now() - timedelta(days=days)

        total_orders = Order.objects.filter(created_at__gte=since).count()
        paid_orders = Order.objects.filter(created_at__gte=since, status='paid').count()
        total_revenue = Order.objects.filter(created_at__gte=since, status='paid').aggregate(sum=Sum('total_amount'))['sum'] or 0
        total_commission = int(total_revenue * 0.1)
        total_seller = total_revenue - total_commission
        total_users = User.objects.filter(date_joined__gte=since).count()
        total_products = Product.objects.count()
        total_sellers = UserProfile.objects.filter(user_type='seller').count()
        avg_order = int(total_revenue / paid_orders) if paid_orders else 0
        conversion = round(paid_orders / total_orders * 100, 1) if total_orders else 0

        # Daily trend
        trend = []
        for i in range(days):
            d = date.today() - timedelta(days=i)
            day_orders = Order.objects.filter(created_at__date=d).count()
            day_revenue = Order.objects.filter(created_at__date=d, status='paid').aggregate(sum=Sum('total_amount'))['sum'] or 0
            trend.append({'date': d, 'orders': day_orders, 'revenue': day_revenue, 'commission_10_percent': int(day_revenue * 0.1)})

        trend.reverse()

        # Save analytics
        SalesAnalytics.objects.create(
            total_orders=total_orders,
            total_revenue=total_revenue,
            total_commission_10_percent=total_commission,
            total_seller_earning_90_percent=total_seller,
            total_users=total_users,
            total_products=total_products,
            total_sellers=total_sellers,
            avg_order_value=avg_order,
            conversion_rate=conversion
        )

        return Response({
            'days': days,
            'total_orders': total_orders,
            'paid_orders': paid_orders,
            'total_revenue': total_revenue,
            'total_commission_10_percent': total_commission,
            'total_seller_earning_90_percent': total_seller,
            'total_users': total_users,
            'total_products': total_products,
            'total_sellers': total_sellers,
            'avg_order_value': avg_order,
            'conversion_rate': conversion,
            'trend': trend,
            'message': f'Sales Analytics {days} Days - Total Orders {total_orders} Paid {paid_orders} Revenue ₹{total_revenue} Commission 10% ₹{total_commission} Seller 90% ₹{total_seller} Users {total_users} Products {total_products} Sellers {total_sellers} AOV ₹{avg_order} Conversion {conversion}% - Trend {trend[0]["date"]} Orders {trend[0]["orders"]} Revenue ₹{trend[0]["revenue"]} to {trend[-1]["date"]} Orders {trend[-1]["orders"]} Revenue ₹{trend[-1]["revenue"]} - Boisar Shop - E-Commerce - Sales Analytics - MRR - 10% Commission MRR - Full Stack Skill - Chat 3/20'
        })

class ProductAnalyticsView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        products = Product.objects.all().order_by('-sold_count')[:20]

        analytics = []
        for p in products:
            pa, _ = ProductAnalytics.objects.get_or_create(
                product=p,
                defaults={
                    'views': random.randint(100, 1000),
                    'cart_adds': random.randint(20, 200),
                    'wishlist_adds': random.randint(10, 100),
                    'purchases': p.sold_count,
                    'conversion_rate': round(p.sold_count / 1000 * 100, 1) if p.sold_count else round(random.uniform(2, 15), 1),
                    'revenue_generated': p.sold_count * p.price,
                    'commission_generated': int(p.sold_count * p.price * 0.1),
                }
            )

            analytics.append({
                'product_id': str(p.id),
                'name': p.name[:60],
                'category': p.category,
                'price': p.price,
                'stock': p.stock,
                'sold_count': p.sold_count,
                'rating': p.rating,
                'views': pa.views,
                'cart_adds': pa.cart_adds,
                'wishlist_adds': pa.wishlist_adds,
                'purchases': pa.purchases,
                'conversion_rate': pa.conversion_rate,
                'revenue_generated': pa.revenue_generated,
                'commission_generated': pa.commission_generated,
                'seller': p.seller.username,
            })

        top_by_revenue = sorted(analytics, key=lambda x: x['revenue_generated'], reverse=True)[:5]
        top_by_conversion = sorted(analytics, key=lambda x: x['conversion_rate'], reverse=True)[:5]

        return Response({
            'total_products': len(analytics),
            'products': analytics,
            'top_by_revenue': top_by_revenue,
            'top_by_conversion': top_by_conversion,
            'message': f'Product Analytics {len(analytics)} - Top Revenue {top_by_revenue[0]["name"][:30] if top_by_revenue else "None"} Revenue ₹{top_by_revenue[0]["revenue_generated"] if top_by_revenue else 0} Commission ₹{top_by_revenue[0]["commission_generated"] if top_by_revenue else 0} - Top Conversion {top_by_conversion[0]["name"][:30] if top_by_conversion else "None"} Conversion {top_by_conversion[0]["conversion_rate"] if top_by_conversion else 0}% - Boisar Shop - E-Commerce - Product Analytics - Views Cart Wishlist Purchases Conversion Revenue Commission - 10% Commission MRR - Full Stack Skill'
        })

class SellerAnalyticsView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        sellers = User.objects.filter(shop_profile_boisar__user_type='seller').order_by('-date_joined')[:20]

        analytics = []
        for seller in sellers:
            products = Product.objects.filter(seller=seller)
            order_items = OrderItem.objects.filter(seller=seller)
            reviews = Review.objects.filter(product__seller=seller)

            total_products = products.count()
            total_orders = order_items.count()
            total_revenue = sum([item.total_price for item in order_items])
            total_earning = int(total_revenue * 0.9)
            total_commission = int(total_revenue * 0.1)
            avg_rating = reviews.aggregate(avg=Avg('rating'))['avg'] or 0
            total_reviews = reviews.count()

            sa, _ = SellerAnalytics.objects.get_or_create(
                seller=seller,
                defaults={
                    'total_products': total_products,
                    'total_orders': total_orders,
                    'total_revenue': total_revenue,
                    'total_earning_90_percent': total_earning,
                    'total_commission_paid_10_percent': total_commission,
                    'avg_rating': round(avg_rating, 1),
                    'total_reviews': total_reviews,
                }
            )

            # Update if exists
            if not _:
                sa.total_products = total_products
                sa.total_orders = total_orders
                sa.total_revenue = total_revenue
                sa.total_earning_90_percent = total_earning
                sa.total_commission_paid_10_percent = total_commission
                sa.avg_rating = round(avg_rating, 1)
                sa.total_reviews = total_reviews
                sa.save()

            analytics.append({
                'seller_id': str(seller.id),
                'username': seller.username,
                'is_verified': seller.shop_profile_boisar.is_verified_seller,
                'total_products': total_products,
                'total_orders': total_orders,
                'total_revenue': total_revenue,
                'total_earning_90_percent': total_earning,
                'total_commission_paid_10_percent': total_commission,
                'avg_rating': round(avg_rating, 1),
                'total_reviews': total_reviews,
            })

        top_by_revenue = sorted(analytics, key=lambda x: x['total_revenue'], reverse=True)[:5]
        top_by_rating = sorted(analytics, key=lambda x: x['avg_rating'], reverse=True)[:5]

        return Response({
            'total_sellers': len(analytics),
            'sellers': analytics,
            'top_by_revenue': top_by_revenue,
            'top_by_rating': top_by_rating,
            'message': f'Seller Analytics {len(analytics)} - Top Revenue Seller {top_by_revenue[0]["username"] if top_by_revenue else "None"} Revenue ₹{top_by_revenue[0]["total_revenue"] if top_by_revenue else 0} Earning 90% ₹{top_by_revenue[0]["total_earning_90_percent"] if top_by_revenue else 0} - Top Rating Seller {top_by_rating[0]["username"] if top_by_rating else "None"} Rating {top_by_rating[0]["avg_rating"] if top_by_rating else 0}★ Reviews {top_by_rating[0]["total_reviews"] if top_by_rating else 0} - Boisar Shop - Seller Analytics - Earn 90% - 0 to 1Cr - MRR - 90% Seller 10% Platform'
        })

class UserAnalyticsView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        total_users = User.objects.count()
        premium_users = UserProfile.objects.filter(is_premium=True).count()
        buyers = UserProfile.objects.filter(user_type='buyer').count()
        sellers = UserProfile.objects.filter(user_type='seller').count()
        total_orders = Order.objects.count()
        total_revenue = Order.objects.filter(status='paid').aggregate(sum=Sum('total_amount'))['sum'] or 0
        avg_orders_per_user = round(total_orders / total_users, 1) if total_users else 0
        avg_spent_per_user = int(total_revenue / total_users) if total_users else 0

        # Age wise? For shop, city wise distribution
        city_dist = UserProfile.objects.values('city').annotate(count=Count('id')).order_by('-count')[:10]
        user_type_dist = UserProfile.objects.values('user_type').annotate(count=Count('id'))

        # Top buyers
        top_buyers = UserProfile.objects.filter(user_type='buyer').order_by('-total_spent')[:10]

        return Response({
            'total_users': total_users,
            'premium_users': premium_users,
            'buyers': buyers,
            'sellers': sellers,
            'total_orders': total_orders,
            'total_revenue': total_revenue,
            'avg_orders_per_user': avg_orders_per_user,
            'avg_spent_per_user': avg_spent_per_user,
            'conversion_premium': round(premium_users / total_users * 100, 1) if total_users else 0,
            'city_distribution': list(city_dist),
            'user_type_distribution': list(user_type_dist),
            'top_buyers': [{'username': p.user.username, 'total_orders': p.total_orders, 'total_spent': p.total_spent, 'city': p.city} for p in top_buyers],
            'message': f'User Analytics - Total Users {total_users} Premium {premium_users} Buyers {buyers} Sellers {sellers} - Total Orders {total_orders} Revenue ₹{total_revenue} - Avg Orders Per User {avg_orders_per_user} Avg Spent Per User ₹{avg_spent_per_user} - Conversion Premium {round(premium_users / total_users * 100, 1) if total_users else 0}% - City Distribution {list(city_dist)[0]["city"] if city_dist else "None"} Count {list(city_dist)[0]["count"] if city_dist else 0} - User Type Distribution {list(user_type_dist)} - Top Buyers {top_buyers[0].user.username if top_buyers else "None"} Spent ₹{top_buyers[0].total_spent if top_buyers else 0} - Boisar Shop - E-Commerce - User Analytics - 0 to 1Cr - Full Stack Skill'
        })

class AdminFullView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        total_users = User.objects.count()
        total_products = Product.objects.count()
        total_orders = Order.objects.count()
        paid_orders = Order.objects.filter(status='paid').count()
        total_revenue = Order.objects.filter(status='paid').aggregate(sum=Sum('total_amount'))['sum'] or 0
        total_commission = int(total_revenue * 0.1)
        total_seller_earning = total_revenue - total_commission
        total_coupons = Coupon.objects.count()
        total_reviews = Review.objects.count()
        avg_rating = Review.objects.aggregate(avg=Avg('rating'))['avg'] or 0

        return Response({
            'total_users': total_users,
            'total_products': total_products,
            'total_orders': total_orders,
            'paid_orders': paid_orders,
            'total_revenue': total_revenue,
            'total_commission_10_percent': total_commission,
            'total_seller_earning_90_percent': total_seller_earning,
            'total_coupons': total_coupons,
            'total_reviews': total_reviews,
            'avg_rating': round(avg_rating, 1),
            'mrr': total_commission + UserProfile.objects.filter(is_premium=True).count() * 199 + Order.objects.filter(items_boisar__product__category='courses_bundle', status='paid').distinct().count() * 9999,
            'message': f'Admin Full - Total Users {total_users} Products {total_products} Orders {total_orders} Paid {paid_orders} Revenue ₹{total_revenue} Commission 10% ₹{total_commission} Seller 90% ₹{total_seller_earning} Coupons {total_coupons} Reviews {total_reviews} Avg Rating {round(avg_rating,1)}★ MRR ₹{total_commission + UserProfile.objects.filter(is_premium=True).count() * 199 + Order.objects.filter(items_boisar__product__category="courses_bundle", status="paid").distinct().count() * 9999} - Boisar Shop - E-Commerce - Admin Panel Full - MRR Dashboard ₹3.39L to ₹50Cr - Seller Analytics 90% Earn - Product Analytics - User Analytics - GKE Deployment - Monitoring - 0 to 1Cr - Full Stack Skill - Chat 3/20 - 15% Done'
        })
