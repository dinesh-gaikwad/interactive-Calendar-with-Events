from django.urls import path, include
from django.views.generic import TemplateView
from apps.products.search_views import AdvancedSearchView, SearchSuggestionsView
from apps.orders.tracking_views import OrderTrackingView

urlpatterns_chat2 = [
    path('api/search/', AdvancedSearchView.as_view(), name='advanced-search-elasticsearch-mock-boisar-shop'),
    path('api/search/suggestions/', SearchSuggestionsView.as_view(), name='search-suggestions-boisar-shop'),
    path('api/orders/<uuid:order_id>/tracking/', OrderTrackingView.as_view(), name='order-tracking-boisar-shop'),
    path('search/', TemplateView.as_view(template_name='search_advanced.html'), name='search-advanced-view'),
    path('checkout/', TemplateView.as_view(template_name='checkout.html'), name='checkout-view-chat2'),
    path('order/<uuid:order_id>/tracking/', TemplateView.as_view(template_name='order_tracking.html'), name='order-tracking-view'),
]

# In main urls.py add: from .urls_chat2 import urlpatterns_chat2; urlpatterns += urlpatterns_chat2
# Chat 2/20 - Payment Razorpay Reviews Coupons Search Filters Tracking - Boisar Shop - 10% Done
