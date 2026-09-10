from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Review, ReviewHelpful
from apps.products.models import Product
from apps.orders.models import Order, OrderItem
from django.db.models import Avg, Count

class ProductReviewsView(APIView):
    permission_classes = [AllowAny]
    def get(self, request, product_id):
        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return Response({'success': False, 'message': f'Product {product_id} not found - Boisar Shop'}, status=404)

        reviews = Review.objects.filter(product=product).order_by('-created_at')[:20]
        avg_rating = reviews.aggregate(avg=Avg('rating'))['avg'] or 0
        rating_counts = reviews.values('rating').annotate(count=Count('id')).order_by('-rating')

        return Response({
            'product_id': str(product.id),
            'product_name': product.name,
            'avg_rating': round(avg_rating, 1),
            'total_reviews': reviews.count(),
            'rating_distribution': list(rating_counts),
            'reviews': [{
                'id': str(r.id),
                'user': r.user.username,
                'rating': r.rating,
                'title': r.title,
                'comment': r.comment[:200],
                'is_verified_purchase': r.is_verified_purchase,
                'helpful_count': r.helpful_count,
                'created_at': r.created_at,
            } for r in reviews],
            'message': f'Reviews {reviews.count()} - Product {product.name[:30]} - Avg {round(avg_rating,1)}★ - Distribution {list(rating_counts)} - Boisar Shop - E-Commerce - 5★ Reviews - Boisar Special - 10% Commission MRR'
        })

class CreateReviewView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        product_id = request.data.get('product_id')
        rating = int(request.data.get('rating', 5))
        title = request.data.get('title', '')
        comment = request.data.get('comment', '')

        if not product_id:
            return Response({'success': False, 'message': 'product_id required - Boisar Shop - Reviews'}, status=400)

        if rating < 1 or rating > 5:
            return Response({'success': False, 'message': 'rating 1-5 - Boisar Shop - 5★ Reviews'}, status=400)

        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return Response({'success': False, 'message': f'Product {product_id} not found - Boisar Shop'}, status=404)

        # Check verified purchase
        is_verified = OrderItem.objects.filter(order__user=request.user, product=product, order__status='paid').exists() or OrderItem.objects.filter(order__user=request.user, product=product).exists()

        review, created = Review.objects.get_or_create(
            user=request.user,
            product=product,
            defaults={
                'rating': rating,
                'title': title,
                'comment': comment,
                'is_verified_purchase': is_verified,
            }
        )

        if not created:
            review.rating = rating
            review.title = title
            review.comment = comment
            review.is_verified_purchase = is_verified
            review.save(update_fields=['rating','title','comment','is_verified_purchase'])

        # Update product rating
        all_reviews = Review.objects.filter(product=product)
        avg = all_reviews.aggregate(avg=Avg('rating'))['avg'] or 0
        product.rating = round(avg, 1)
        product.total_reviews = all_reviews.count()
        product.save(update_fields=['rating','total_reviews'])

        return Response({
            'success': True,
            'review_id': str(review.id),
            'rating': rating,
            'is_verified_purchase': is_verified,
            'product_avg_rating': product.rating,
            'total_reviews': product.total_reviews,
            'created': created,
            'message': f'{"✅ Review Created" if created else "✅ Review Updated"} - ID {str(review.id)[:6]} - Product {product.name[:30]} - Rating {rating}★ - Verified {is_verified} - Title {title[:20]} - Comment {comment[:40]}... - Product Avg {product.rating}★ Total {product.total_reviews} - User {request.user.username} - Boisar Shop - E-Commerce - 5★ Reviews - Boisar Special - 10% Commission MRR'
        })

class MyReviewsView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        reviews = Review.objects.filter(user=request.user).order_by('-created_at')[:20]
        return Response({
            'total': reviews.count(),
            'reviews': [{'id': str(r.id), 'product': r.product.name[:40], 'product_id': str(r.product.id), 'rating': r.rating, 'title': r.title, 'is_verified': r.is_verified_purchase, 'helpful': r.helpful_count, 'created_at': r.created_at} for r in reviews],
            'message': f'My Reviews {reviews.count()} - User {request.user.username} - Boisar Shop - E-Commerce - 5★ Reviews'
        })

class HelpfulReviewView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request, review_id):
        try:
            review = Review.objects.get(id=review_id)
        except Review.DoesNotExist:
            return Response({'success': False, 'message': f'Review {review_id} not found - Boisar Shop'}, status=404)

        helpful, created = ReviewHelpful.objects.get_or_create(user=request.user, review=review)

        if created:
            review.helpful_count += 1
            review.save(update_fields=['helpful_count'])
            return Response({'success': True, 'helpful_count': review.helpful_count, 'message': f'✅ Marked Helpful - Review {str(review.id)[:6]} - Product {review.product.name[:20]} - Helpful Count {review.helpful_count} - User {request.user.username} - Boisar Shop'})
        else:
            helpful.delete()
            review.helpful_count = max(0, review.helpful_count - 1)
            review.save(update_fields=['helpful_count'])
            return Response({'success': True, 'helpful_count': review.helpful_count, 'message': f'✅ Removed Helpful - Review {str(review.id)[:6]} - Product {review.product.name[:20]} - Helpful Count {review.helpful_count} - User {request.user.username} - Boisar Shop'})
