from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Order
from datetime import timedelta
from django.utils import timezone
import random

class OrderTrackingView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, order_id):
        try:
            order = Order.objects.get(id=order_id, user=request.user)
        except Order.DoesNotExist:
            return Response({'success': False, 'message': f'Order {order_id} not found - Boisar Shop'}, status=404)

        # Mock tracking timeline - In prod integrate Shiprocket / Delhivery / BlueDart API
        status_order = ['pending','paid','shipped','delivered']
        current_index = status_order.index(order.status) if order.status in status_order else 0

        timeline = []
        base_time = order.created_at

        for i, status in enumerate(status_order):
            if i <= current_index:
                at = base_time + timedelta(hours=i*24 + random.randint(1,12))
                timeline.append({
                    'status': status,
                    'title': {
                        'pending': 'Order Placed - Pending Payment - Boisar Shop',
                        'paid': 'Order Paid - Razorpay Success - Seller Notified - Boisar Palghar - 10% Commission MRR',
                        'shipped': 'Order Shipped - Seller Shipped - Tracking ID Generated - Boisar Shop - E-Commerce - Shiprocket Delhivery',
                        'delivered': 'Order Delivered - Buyer Received - Boisar Shop - 0 to 1Cr - 5★ Review Next'
                    }[status],
                    'description': {
                        'pending': f'Order {order.order_number} placed - Pending payment - Total ₹{order.total_amount} - Commission 10% ₹{order.commission_amount} - Seller 90% ₹{order.seller_amount} - Boisar Shop',
                        'paid': f'Payment verified - Razorpay Payment ID {order.razorpay_payment_id[:20] if order.razorpay_payment_id else "Pending"}... - Amount ₹{order.total_amount} - Commission 10% ₹{order.commission_amount} - Seller notified - Boisar Palghar - MRR',
                        'shipped': f'Seller shipped order - Tracking ID SHIP{order.order_number[-6:]}BOISAR1CR - Courier Shiprocket Delhivery BlueDart - Expected delivery {at + timedelta(days=3)} - Boisar Shop - E-Commerce',
                        'delivered': f'Order delivered - Buyer {order.user.username} received - Total ₹{order.total_amount} - Commission ₹{order.commission_amount} - Seller ₹{order.seller_amount} - Boisar Shop - 0 to 1Cr - Review product 5★ - Boisar Legacy'
                    }[status],
                    'at': at,
                    'is_completed': True,
                    'is_current': i == current_index,
                })
            else:
                timeline.append({
                    'status': status,
                    'title': {
                        'pending': 'Order Placed - Pending Payment - Boisar Shop',
                        'paid': 'Order Paid - Razorpay Success',
                        'shipped': 'Order Shipped - Seller Shipped',
                        'delivered': 'Order Delivered - Buyer Received'
                    }[status],
                    'description': f'Pending - Will be completed after {status_order[i-1]} - Boisar Shop - E-Commerce - Order Tracking',
                    'at': None,
                    'is_completed': False,
                    'is_current': False,
                })

        return Response({
            'order_id': str(order.id),
            'order_number': order.order_number,
            'status': order.status,
            'total_amount': order.total_amount,
            'commission_10_percent': order.commission_amount,
            'seller_amount_90_percent': order.seller_amount,
            'tracking_id': f'SHIP{order.order_number[-6:]}BOISAR1CR',
            'courier': 'Shiprocket / Delhivery / BlueDart - Boisar Shop - E-Commerce - Tracking API Mock',
            'expected_delivery': base_time + timedelta(days=5),
            'timeline': timeline,
            'items': [{'product': item.product.name[:40], 'seller': item.seller.username, 'quantity': item.quantity, 'price': item.price, 'total': item.total_price} for item in order.items_boisar.all()],
            'message': f'Order Tracking - Order {order.order_number} - Status {order.status} - Total ₹{order.total_amount} - Commission ₹{order.commission_amount} - Seller ₹{order.seller_amount} - Tracking ID SHIP{order.order_number[-6:]}BOISAR1CR - Courier Shiprocket Delhivery BlueDart - Expected {base_time + timedelta(days=5)} - Timeline {len(timeline)} steps - Current {current_index+1}/{len(status_order)} - Boisar Shop - E-Commerce - Order Tracking - Shiprocket Delhivery Mock - Full Stack Skill'
        })
