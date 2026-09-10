from django.urls import path
from .views import MRRDashboardView, SalesAnalyticsView, ProductAnalyticsView, SellerAnalyticsView, UserAnalyticsView, AdminFullView

urlpatterns = [
    path('mrr-dashboard/', MRRDashboardView.as_view(), name='mrr-dashboard-boisar-shop-50Cr-roadmap'),
    path('sales/', SalesAnalyticsView.as_view(), name='sales-analytics-boisar-shop'),
    path('products/', ProductAnalyticsView.as_view(), name='product-analytics-boisar-shop'),
    path('sellers/', SellerAnalyticsView.as_view(), name='seller-analytics-boisar-shop-90-percent-earn'),
    path('users/', UserAnalyticsView.as_view(), name='user-analytics-boisar-shop'),
    path('admin-full/', AdminFullView.as_view(), name='admin-full-boisar-shop-e-commerce'),
]
