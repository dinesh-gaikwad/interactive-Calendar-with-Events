from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum

class SellerDashboardView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        from apps.products.models import Product
        from apps.orders.models import OrderItem

        products = Product.objects.filter(seller=request.user)
        order_items = OrderItem.objects.filter(seller=request.user)

        total_products = products.count()
        total_stock = sum([p.stock for p in products])
        total_sold = sum([p.sold_count for p in products])
        total_earning = int(sum([item.total_price * 0.9 for item in order_items]))
        total_commission_paid = int(sum([item.total_price * 0.1 for item in order_items]))

        return Response({
            'seller': request.user.username,
            'is_verified_seller': request.user.shop_profile_boisar.is_verified_seller,
            'total_products': total_products,
            'total_stock': total_stock,
            'total_sold': total_sold,
            'total_earning_90_percent': total_earning,
            'total_commission_paid_10_percent': total_commission_paid,
            'products': [{'id': str(p.id), 'name': p.name[:40], 'price': p.price, 'stock': p.stock, 'sold': p.sold_count, 'rating': p.rating} for p in products[:10]],
            'message': f'Seller Dashboard - Seller {request.user.username} - Verified {request.user.shop_profile_boisar.is_verified_seller} - Products {total_products} - Stock {total_stock} - Sold {total_sold} - Earning 90% ₹{total_earning} - Commission Paid 10% ₹{total_commission_paid} - Boisar Shop - Seller - Earn 90% - 0 to 1Cr - MRR - Full Stack Skill'
        })
