from django.urls import path
from .views import CreateOrderView, MyOrdersView, OrderDetailView, SellerOrdersView

urlpatterns = [
    path('create/', CreateOrderView.as_view(), name='create-order-boisar-shop'),
    path('my-orders/', MyOrdersView.as_view(), name='my-orders-boisar'),
    path('seller-orders/', SellerOrdersView.as_view(), name='seller-orders-boisar'),
    path('<uuid:order_id>/', OrderDetailView.as_view(), name='order-detail-boisar-shop'),
]
