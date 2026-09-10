from django.urls import path
from .views import CartView, AddToCartView, RemoveFromCartView, WishlistView

urlpatterns = [
    path('', CartView.as_view(), name='cart-view-boisar-shop'),
    path('add/', AddToCartView.as_view(), name='add-to-cart-boisar'),
    path('remove/<uuid:product_id>/', RemoveFromCartView.as_view(), name='remove-from-cart-boisar'),
    path('wishlist/', WishlistView.as_view(), name='wishlist-boisar-shop'),
]
