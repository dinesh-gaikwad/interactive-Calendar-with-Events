from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Cart, Wishlist
from apps.products.models import Product

class CartView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        items = Cart.objects.filter(user=request.user).select_related('product')
        total = sum([item.total_price for item in items])
        total_items = sum([item.quantity for item in items])
        commission = int(total * 0.1)

        return Response({
            'total_items': total_items,
            'total_price': total,
            'commission_10_percent': commission,
            'seller_earning_90_percent': total - commission,
            'items': [{
                'product_id': str(item.product.id),
                'name': item.product.name,
                'slug': item.product.slug,
                'price': item.product.price,
                'quantity': item.quantity,
                'total_price': item.total_price,
                'stock': item.product.stock,
                'seller': item.product.seller.username,
            } for item in items],
            'message': f'Cart {total_items} items - Total ₹{total} - Commission 10% ₹{commission} - Seller Earn 90% ₹{total - commission} - User {request.user.username} - Boisar Shop - E-Commerce - 0 to 1Cr - Full Stack Skill'
        })

class AddToCartView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        product_id = request.data.get('product_id')
        quantity = int(request.data.get('quantity', 1))
        variant_data = request.data.get('variant_data', {})

        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return Response({'success': False, 'message': f'Product {product_id} not found - Boisar Shop'}, status=404)

        if product.stock < quantity:
            return Response({'success': False, 'message': f'Stock {product.stock} < Qty {quantity} - Product {product.name[:20]} - Boisar Shop'}, status=400)

        cart_item, created = Cart.objects.get_or_create(
            user=request.user,
            product=product,
            defaults={'quantity': quantity, 'variant_data': variant_data}
        )

        if not created:
            cart_item.quantity += quantity
            cart_item.variant_data = variant_data
            cart_item.save()

        return Response({
            'success': True,
            'product': product.name[:40],
            'quantity': cart_item.quantity,
            'total_price': cart_item.total_price,
            'message': f'✅ Added to Cart - Product {product.name[:30]} - Qty {cart_item.quantity} - Total ₹{cart_item.total_price} - User {request.user.username} - Boisar Shop - E-Commerce - 0 to 1Cr - 10% Commission MRR Extra'
        })

class RemoveFromCartView(APIView):
    permission_classes = [IsAuthenticated]
    def delete(self, request, product_id):
        try:
            item = Cart.objects.get(user=request.user, product_id=product_id)
            item.delete()
            return Response({'success': True, 'message': f'✅ Removed from Cart - Product ID {str(product_id)[:6]} - User {request.user.username} - Boisar Shop'})
        except Cart.DoesNotExist:
            return Response({'success': False, 'message': 'Not in cart - Boisar Shop'}, status=404)

class WishlistView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        items = Wishlist.objects.filter(user=request.user).select_related('product')[:20]
        return Response({
            'total': items.count(),
            'items': [{'product_id': str(i.product.id), 'name': i.product.name, 'slug': i.product.slug, 'price': i.product.price} for i in items],
            'message': f'Wishlist {items.count()} - User {request.user.username} - Boisar Shop'
        })

    def post(self, request):
        product_id = request.data.get('product_id')
        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return Response({'success': False, 'message': 'Product not found - Boisar Shop'}, status=404)

        item, created = Wishlist.objects.get_or_create(user=request.user, product=product)
        return Response({
            'success': True,
            'created': created,
            'product': product.name[:40],
            'message': f'{"✅ Added to Wishlist" if created else "Already in Wishlist"} - Product {product.name[:30]} - User {request.user.username} - Boisar Shop'
        })
