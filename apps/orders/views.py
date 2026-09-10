from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Order, OrderItem
from apps.cart.models import Cart
from apps.products.models import Product

class CreateOrderView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        shipping_address = request.data.get('shipping_address', '')
        cart_items = Cart.objects.filter(user=request.user).select_related('product')

        if not cart_items.exists():
            return Response({'success': False, 'message': 'Cart empty - Add products first - Boisar Shop'}, status=400)

        total = sum([item.total_price for item in cart_items])

        order = Order.objects.create(
            user=request.user,
            total_amount=total,
            shipping_address=shipping_address,
            status='pending'
        )

        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                seller=item.product.seller,
                quantity=item.quantity,
                price=item.product.price,
                total_price=item.total_price
            )
            # Reduce stock + increase sold count
            item.product.stock -= item.quantity
            item.product.sold_count += item.quantity
            item.product.save(update_fields=['stock','sold_count'])

        # Clear cart
        cart_items.delete()

        # Update user profile
        profile = request.user.shop_profile_boisar
        profile.total_orders += 1
        profile.total_spent += total
        profile.save(update_fields=['total_orders','total_spent'])

        return Response({
            'success': True,
            'order_id': str(order.id),
            'order_number': order.order_number,
            'total_amount': order.total_amount,
            'commission_10_percent': order.commission_amount,
            'seller_amount_90_percent': order.seller_amount,
            'status': order.status,
            'message': f'✅ Order Created - Number {order.order_number} - Total ₹{order.total_amount} - Commission 10% ₹{order.commission_amount} - Seller Earn 90% ₹{order.seller_amount} - Status {order.status} - User {request.user.username} - Items {order.items_boisar.count()} - Boisar Shop - E-Commerce - 0 to 1Cr - Razorpay Payment Next - MRR ₹{order.commission_amount} - Full Stack Skill'
        })

class MyOrdersView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        orders = Order.objects.filter(user=request.user).order_by('-created_at')[:20]
        return Response({
            'total': orders.count(),
            'orders': [{
                'id': str(o.id),
                'order_number': o.order_number,
                'total_amount': o.total_amount,
                'commission_amount': o.commission_amount,
                'seller_amount': o.seller_amount,
                'status': o.status,
                'items_count': o.items_boisar.count(),
                'created_at': o.created_at,
            } for o in orders],
            'message': f'My Orders {orders.count()} - User {request.user.username} - Total Spent ₹{request.user.shop_profile_boisar.total_spent} - Boisar Shop - E-Commerce'
        })

class OrderDetailView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, order_id):
        try:
            order = Order.objects.get(id=order_id, user=request.user)
        except Order.DoesNotExist:
            return Response({'success': False, 'message': f'Order {order_id} not found - Boisar Shop'}, status=404)

        return Response({
            'id': str(order.id),
            'order_number': order.order_number,
            'total_amount': order.total_amount,
            'commission_amount': order.commission_amount,
            'seller_amount': order.seller_amount,
            'status': order.status,
            'shipping_address': order.shipping_address,
            'payment_id': order.payment_id,
            'razorpay_order_id': order.razorpay_order_id,
            'razorpay_payment_id': order.razorpay_payment_id,
            'items': [{
                'product': item.product.name,
                'seller': item.seller.username,
                'quantity': item.quantity,
                'price': item.price,
                'total_price': item.total_price,
            } for item in order.items_boisar.all()],
            'message': f'Order Detail - {order.order_number} - Total ₹{order.total_amount} - Commission ₹{order.commission_amount} - Seller ₹{order.seller_amount} - Status {order.status} - User {request.user.username} - Boisar Shop - E-Commerce - MRR'
        })

class SellerOrdersView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        items = OrderItem.objects.filter(seller=request.user).select_related('order','product').order_by('-order__created_at')[:50]
        total_earning = sum([item.total_price * 0.9 for item in items])
        total_commission = sum([item.total_price * 0.1 for item in items])

        return Response({
            'total_items': items.count(),
            'total_earning_90_percent': int(total_earning),
            'total_commission_10_percent': int(total_commission),
            'items': [{
                'order_number': item.order.order_number,
                'product': item.product.name[:30],
                'quantity': item.quantity,
                'price': item.price,
                'total_price': item.total_price,
                'earning_90': int(item.total_price * 0.9),
                'commission_10': int(item.total_price * 0.1),
                'status': item.order.status,
                'buyer': item.order.user.username,
                'created_at': item.order.created_at,
            } for item in items],
            'message': f'Seller Orders {items.count()} - Seller {request.user.username} - Earning 90% ₹{int(total_earning)} - Commission 10% Platform ₹{int(total_commission)} - Boisar Shop - Seller Dashboard - 0 to 1Cr - MRR - 90% Seller 10% Platform'
        })
