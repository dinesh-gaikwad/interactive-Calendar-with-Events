from django.urls import path
from .views import ProductListView, ProductDetailView, ProductCreateView, FeaturedProductsView, BestSellersView

urlpatterns = [
    path('', ProductListView.as_view(), name='product-list-boisar-shop'),
    path('featured/', FeaturedProductsView.as_view(), name='featured-products-boisar'),
    path('best-sellers/', BestSellersView.as_view(), name='best-sellers-boisar'),
    path('create/', ProductCreateView.as_view(), name='product-create-boisar-seller'),
    path('<slug:slug>/', ProductDetailView.as_view(), name='product-detail-boisar'),
]
