from django.urls import path
from .views import CreateRazorpayOrderView, VerifyPaymentView, PaymentHistoryView, CouponListView, ApplyCouponView, RemoveCouponView

urlpatterns = [
    path('create-order/', CreateRazorpayOrderView.as_view(), name='create-razorpay-order-boisar-shop'),
    path('verify/', VerifyPaymentView.as_view(), name='verify-payment-boisar-shop-razorpay'),
    path('history/', PaymentHistoryView.as_view(), name='payment-history-boisar-shop'),
    path('coupons/', CouponListView.as_view(), name='coupon-list-boisar-shop'),
    path('coupons/apply/', ApplyCouponView.as_view(), name='apply-coupon-boisar-shop'),
    path('coupons/remove/', RemoveCouponView.as_view(), name='remove-coupon-boisar-shop'),
]
