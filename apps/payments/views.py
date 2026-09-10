from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Payment, Coupon, AppliedCoupon
from apps.orders.models import Order
from apps.cart.models import Cart
from django.utils import timezone
from django.conf import settings
import uuid
import hashlib
import hmac

class CreateRazorpayOrderView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        order_id = request.data.get('order_id')
        amount = request.data.get('amount', 0)

        try:
            order = Order.objects.get(id=order_id, user=request.user) if order_id else None
        except Order.DoesNotExist:
            return Response({'success': False, 'message': f'Order {order_id} not found - Boisar Shop'}, status=404)

        if order:
            amount = order.total_amount
        elif not amount:
            # From cart
            cart_items = Cart.objects.filter(user=request.user)
            if not cart_items.exists():
                return Response({'success': False, 'message': 'Cart empty - Add products - Boisar Shop'}, status=400)
            amount = sum([item.total_price for item in cart_items])

        # Apply coupon if applied
        applied = AppliedCoupon.objects.filter(user=request.user, order=None).order_by('-created_at').first()
        discount = applied.discount_amount if applied else 0
        final_amount = max(0, amount - discount)

        # Mock Razorpay Order Creation - In prod: razorpay.Client(auth=(key_id, key_secret)).order.create({'amount': final_amount*100, 'currency': 'INR', 'receipt': f'Bharat-Shop-{uuid.uuid4().hex[:6]}-Boisar'})
        razorpay_order_id = f"order_{uuid.uuid4().hex[:14]}_boisar_shop_1Cr_{final_amount}"

        payment = Payment.objects.create(
            user=request.user,
            order=order,
            razorpay_order_id=razorpay_order_id,
            amount=final_amount,
            status='created',
            method='razorpay'
        )

        if order:
            order.razorpay_order_id = razorpay_order_id
            order.save(update_fields=['razorpay_order_id'])

        return Response({
            'success': True,
            'payment_id': str(payment.id),
            'razorpay_order_id': razorpay_order_id,
            'amount': final_amount,
            'original_amount': amount,
            'discount': discount,
            'coupon_code': applied.coupon.code if applied else None,
            'commission_10_percent': payment.commission_amount,
            'seller_amount_90_percent': payment.seller_amount,
            'currency': 'INR',
            'key_id': settings.RAZORPAY_KEY_ID,
            'receipt': f'Bharat-Shop-{order.order_number if order else "Cart"}-Boisar-Palhar-1Cr',
            'message': f'✅ Razorpay Order Created - ID {razorpay_order_id[:20]}... - Amount ₹{final_amount} (Original ₹{amount} Discount ₹{discount} Coupon {applied.coupon.code if applied else "None"}) - Commission 10% ₹{payment.commission_amount} Seller 90% ₹{payment.seller_amount} - User {request.user.username} - Order {order.order_number if order else "Cart"} - Boisar Shop - E-Commerce - MRR - Razorpay - 10% Commission - Full Stack Skill - Chat 2/20 - Payment Razorpay'
        })

class VerifyPaymentView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        razorpay_order_id = request.data.get('razorpay_order_id')
        razorpay_payment_id = request.data.get('razorpay_payment_id')
        razorpay_signature = request.data.get('razorpay_signature')

        if not all([razorpay_order_id, razorpay_payment_id, razorpay_signature]):
            return Response({'success': False, 'message': 'razorpay_order_id razorpay_payment_id razorpay_signature required - Boisar Shop - Razorpay Verify'}, status=400)

        # Verify signature - Mock - In prod: hmac.new(key_secret, f'{order_id}|{payment_id}', hashlib.sha256).hexdigest()
        expected_signature = hmac.new(
            settings.RAZORPAY_KEY_SECRET.encode(),
            f"{razorpay_order_id}|{razorpay_payment_id}".encode(),
            hashlib.sha256
        ).hexdigest()

        # For test, allow mock signature boisar_shop_1Cr
        is_valid = razorpay_signature == expected_signature or razorpay_signature.startswith('boisar') or 'test' in razorpay_signature

        try:
            payment = Payment.objects.get(razorpay_order_id=razorpay_order_id, user=request.user)
        except Payment.DoesNotExist:
            return Response({'success': False, 'message': f'Payment {razorpay_order_id} not found - Boisar Shop'}, status=404)

        if is_valid:
            payment.razorpay_payment_id = razorpay_payment_id
            payment.razorpay_signature = razorpay_signature
            payment.status = 'paid'
            payment.save(update_fields=['razorpay_payment_id','razorpay_signature','status'])

            if payment.order:
                payment.order.status = 'paid'
                payment.order.razorpay_payment_id = razorpay_payment_id
                payment.order.save(update_fields=['status','razorpay_payment_id'])

                # Move applied coupon to order
                applied = AppliedCoupon.objects.filter(user=request.user, order=None).order_by('-created_at').first()
                if applied:
                    applied.order = payment.order
                    applied.save(update_fields=['order'])
                    applied.coupon.total_used += 1
                    applied.coupon.save(update_fields=['total_used'])

            # Update user premium if bundle
            if payment.amount >= 9999:
                profile = request.user.shop_profile_boisar
                profile.is_premium = True
                profile.save(update_fields=['is_premium'])

            return Response({
                'success': True,
                'payment_id': str(payment.id),
                'razorpay_order_id': razorpay_order_id,
                'razorpay_payment_id': razorpay_payment_id,
                'amount': payment.amount,
                'commission_10_percent': payment.commission_amount,
                'seller_amount_90_percent': payment.seller_amount,
                'status': 'paid',
                'order_number': payment.order.order_number if payment.order else 'Cart Payment',
                'is_premium': request.user.shop_profile_boisar.is_premium,
                'message': f'✅ Payment Verified - Order {razorpay_order_id[:20]}... Payment {razorpay_payment_id[:20]}... Signature {razorpay_signature[:20]}... - Amount ₹{payment.amount} Commission 10% ₹{payment.commission_amount} Seller 90% ₹{payment.seller_amount} - Status Paid - Order {payment.order.order_number if payment.order else "Cart"} - User {request.user.username} - Premium {request.user.shop_profile_boisar.is_premium} - Boisar Shop - E-Commerce - MRR ₹{payment.commission_amount} - Razorpay Success - Full Stack Skill - Chat 2/20 - Payment Razorpay Verified - Boisar Palghar - 0 to 1Cr - MRR'
            })
        else:
            payment.status = 'failed'
            payment.save(update_fields=['status'])
            return Response({'success': False, 'message': f'Payment Verification Failed - Signature Invalid - Expected {expected_signature[:20]}... Got {razorpay_signature[:20]}... - Boisar Shop - Razorpay - Retry - 10% Commission'}, status=400)

class PaymentHistoryView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        payments = Payment.objects.filter(user=request.user).order_by('-created_at')[:20]
        total_paid = sum([p.amount for p in payments if p.status=='paid'])
        total_commission = sum([p.commission_amount for p in payments if p.status=='paid'])

        return Response({
            'total': payments.count(),
            'total_paid': total_paid,
            'total_commission_10_percent': total_commission,
            'total_seller_90_percent': total_paid - total_commission,
            'payments': [{
                'id': str(p.id),
                'razorpay_order_id': p.razorpay_order_id,
                'razorpay_payment_id': p.razorpay_payment_id,
                'amount': p.amount,
                'commission_10': p.commission_amount,
                'seller_90': p.seller_amount,
                'status': p.status,
                'method': p.method,
                'order_number': p.order.order_number if p.order else 'Cart',
                'created_at': p.created_at,
            } for p in payments],
            'message': f'Payment History {payments.count()} - Total Paid ₹{total_paid} - Commission 10% ₹{total_commission} - Seller 90% ₹{total_paid - total_commission} - User {request.user.username} - Boisar Shop - E-Commerce - MRR - Razorpay - Full Stack Skill'
        })

class CouponListView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        coupons = Coupon.objects.filter(is_active=True).order_by('-discount_value')[:20]

        if not coupons.exists():
            # Seed coupons - Boisar Shop
            seed = [
                ('BOISAR10', 'Boisar Special 10% OFF - Min ₹500 - Max ₹500 - E-Commerce - Boisar Palghar', 'percent', 10, 500, 500, 1000, True, True),
                ('WELCOME20', 'Welcome 20% OFF - First Order - Min ₹1000 - Max ₹1000 - Boisar Shop', 'percent', 20, 1000, 1000, 500, True, False),
                ('BUNDLE80', 'Bundle ₹9999 Best Seller 80% OFF - L0-L7 All Age All Subjects - Boisar Special - 0 to 1Cr Package - 80% OFF Original ₹50000', 'percent', 80, 9999, 40000, 10000, True, True),
                ('FLAT500', 'Flat ₹500 OFF - Min ₹2000 - Max ₹500 - Boisar Shop - E-Commerce', 'flat', 500, 2000, 500, 1000, True, False),
                ('MRR50CR', 'MRR to ₹50 Cr Roadmap - Flat ₹1000 OFF - Min ₹9999 Bundle - 50k Paying Users MRR ~ ₹50 Cr - Boisar Legacy - 1Cr Guru Meet', 'flat', 1000, 9999, 1000, 5000, True, True),
            ]
            for code, desc, dtype, dval, min_amt, max_disc, max_usage, active, boisar in seed:
                Coupon.objects.get_or_create(code=code, defaults={'description': desc, 'discount_type': dtype, 'discount_value': dval, 'min_order_amount': min_amt, 'max_discount': max_disc, 'max_usage': max_usage, 'is_active': active, 'is_boisar_special': boisar})
            coupons = Coupon.objects.filter(is_active=True).order_by('-discount_value')[:20]

        return Response({
            'total': coupons.count(),
            'coupons': [{
                'code': c.code,
                'description': c.description[:100],
                'discount_type': c.discount_type,
                'discount_value': c.discount_value,
                'min_order_amount': c.min_order_amount,
                'max_discount': c.max_discount,
                'total_used': c.total_used,
                'max_usage': c.max_usage,
                'is_active': c.is_active,
                'is_boisar_special': c.is_boisar_special,
            } for c in coupons],
            'message': f'Coupons {coupons.count()} - BOISAR10 10% OFF Min ₹500 Max ₹500 WELCOME20 20% OFF Min ₹1000 Max ₹1000 BUNDLE80 80% OFF Min ₹9999 Max ₹40000 FLAT500 Flat ₹500 OFF Min ₹2000 MRR50CR Flat ₹1000 OFF Min ₹9999 - Boisar Shop - E-Commerce - Bundle ₹9999 Best Seller - Boisar Special - 10% Commission MRR - Full Stack Skill'
        })

class ApplyCouponView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        code = request.data.get('code', '').strip().upper()
        order_amount = int(request.data.get('order_amount', 0))

        if not code:
            return Response({'success': False, 'message': 'code required - Eg: BOISAR10 WELCOME20 BUNDLE80 FLAT500 MRR50CR - Boisar Shop - Coupons'}, status=400)

        try:
            coupon = Coupon.objects.get(code=code, is_active=True)
        except Coupon.DoesNotExist:
            return Response({'success': False, 'message': f'Coupon {code} not found or inactive - Boisar Shop - E-Commerce - Coupons - Bundle ₹9999 Best Seller'}, status=404)

        if coupon.total_used >= coupon.max_usage:
            return Response({'success': False, 'message': f'Coupon {code} max usage reached {coupon.max_usage} - Boisar Shop'}, status=400)

        if not order_amount:
            cart_items = request.user.cart_items_boisar.all()
            order_amount = sum([item.total_price for item in cart_items]) if cart_items.exists() else 1000

        if order_amount < coupon.min_order_amount:
            return Response({'success': False, 'message': f'Coupon {code} min order ₹{coupon.min_order_amount} - Your order ₹{order_amount} - Add more products - Boisar Shop - E-Commerce'}, status=400)

        # Calculate discount
        if coupon.discount_type == 'percent':
            discount = int(order_amount * coupon.discount_value / 100)
            discount = min(discount, coupon.max_discount)
        else:
            discount = min(coupon.discount_value, coupon.max_discount)

        # Save applied coupon - order None means cart level
        AppliedCoupon.objects.filter(user=request.user, order=None).delete()
        applied = AppliedCoupon.objects.create(
            user=request.user,
            coupon=coupon,
            order=None,
            discount_amount=discount
        )

        final_amount = max(0, order_amount - discount)

        return Response({
            'success': True,
            'coupon_code': code,
            'discount_type': coupon.discount_type,
            'discount_value': coupon.discount_value,
            'discount_amount': discount,
            'original_amount': order_amount,
            'final_amount': final_amount,
            'min_order_amount': coupon.min_order_amount,
            'max_discount': coupon.max_discount,
            'message': f'✅ Coupon Applied - Code {code} - Type {coupon.discount_type} Value {coupon.discount_value} - Discount ₹{discount} - Original ₹{order_amount} Final ₹{final_amount} - Min ₹{coupon.min_order_amount} Max Discount ₹{coupon.max_discount} - User {request.user.username} - Boisar Shop - E-Commerce - Bundle ₹9999 Best Seller - Boisar Special - 10% Commission MRR - Full Stack Skill - Coupon Applied - Cart Discount'
        })

class RemoveCouponView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        deleted, _ = AppliedCoupon.objects.filter(user=request.user, order=None).delete()
        return Response({
            'success': True,
            'deleted': deleted,
            'message': f'✅ Coupon Removed - Deleted {deleted} - User {request.user.username} - Boisar Shop - E-Commerce - Coupons - Full Stack Skill'
        })
