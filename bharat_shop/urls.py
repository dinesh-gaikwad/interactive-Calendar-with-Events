from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from apps.core.views import HealthCheckView
from django.views.generic import TemplateView
from .urls_chat2 import urlpatterns_chat2
from .urls_chat3 import urlpatterns_chat3

urlpatterns = [
    path('admin/', admin.site.urls),
    path('health/', HealthCheckView.as_view(), name='health-check-shop-boisar-1M'),
    path('api/accounts/', include('apps.accounts.urls')),
    path('api/products/', include('apps.products.urls')),
    path('api/cart/', include('apps.cart.urls')),
    path('api/orders/', include('apps.orders.urls')),
    path('api/payments/', include('apps.payments.urls')),
    path('api/sellers/', include('apps.sellers.urls')),
    path('api/reviews/', include('apps.reviews.urls')),
    path('', TemplateView.as_view(template_name='shop_home.html'), name='shop-home-boisar'),
    path('product/<slug:slug>/', TemplateView.as_view(template_name='product_detail.html'), name='product-detail-view'),
    path('cart/', TemplateView.as_view(template_name='cart.html'), name='cart-view'),
    path('checkout/', TemplateView.as_view(template_name='checkout.html'), name='checkout-view'),
    path('seller/dashboard/', TemplateView.as_view(template_name='seller_dashboard.html'), name='seller-dashboard'),
]

urlpatterns += urlpatterns_chat2 + urlpatterns_chat3

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
