from django.urls import path
from .views import ProductReviewsView, CreateReviewView, MyReviewsView, HelpfulReviewView

urlpatterns = [
    path('product/<uuid:product_id>/', ProductReviewsView.as_view(), name='product-reviews-boisar-shop'),
    path('create/', CreateReviewView.as_view(), name='create-review-boisar-shop'),
    path('my-reviews/', MyReviewsView.as_view(), name='my-reviews-boisar-shop'),
    path('<uuid:review_id>/helpful/', HelpfulReviewView.as_view(), name='helpful-review-boisar-shop'),
]
