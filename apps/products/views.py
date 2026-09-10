from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Product, CATEGORIES
from django.db.models import Q

class ProductListView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        category = request.GET.get('category', '')
        search = request.GET.get('search', '')
        min_price = int(request.GET.get('min_price', 0))
        max_price = int(request.GET.get('max_price', 1000000))

        products = Product.objects.all().order_by('-sold_count')

        if category:
            products = products.filter(category=category)
        if search:
            products = products.filter(Q(name__icontains=search) | Q(description__icontains=search))
        if min_price:
            products = products.filter(price__gte=min_price)
        if max_price < 1000000:
            products = products.filter(price__lte=max_price)

        products = products[:50]

        return Response({
            'total': products.count(),
            'categories': CATEGORIES,
            'products': [{
                'id': str(p.id),
                'name': p.name,
                'slug': p.slug,
                'category': p.category,
                'price': p.price,
                'original_price': p.original_price,
                'discount_percent': p.discount_percent,
                'stock': p.stock,
                'sold_count': p.sold_count,
                'rating': p.rating,
                'is_featured': p.is_featured,
                'is_best_seller': p.is_best_seller,
                'is_boisar_special': p.is_boisar_special,
                'seller': p.seller.username,
                'commission_percent': p.commission_percent,
            } for p in products],
            'message': f'Products {products.count()} - Category {category or "All"} Search {search or "None"} Price ₹{min_price} to ₹{max_price} - Boisar Shop - E-Commerce - 0 to 1Cr - 10% Commission MRR - 100 Products Books Kits Laptop Merch Bundle ₹9999 Best Seller'
        })

class ProductDetailView(APIView):
    permission_classes = [AllowAny]
    def get(self, request, slug):
        try:
            p = Product.objects.get(slug=slug)
        except Product.DoesNotExist:
            return Response({'success': False, 'message': f'Product {slug} not found - Boisar Shop'}, status=404)

        return Response({
            'id': str(p.id),
            'name': p.name,
            'slug': p.slug,
            'category': p.category,
            'description': p.description,
            'price': p.price,
            'original_price': p.original_price,
            'discount_percent': p.discount_percent,
            'stock': p.stock,
            'sold_count': p.sold_count,
            'rating': p.rating,
            'total_reviews': p.total_reviews,
            'images': p.images,
            'specifications': p.specifications,
            'is_featured': p.is_featured,
            'is_best_seller': p.is_best_seller,
            'is_boisar_special': p.is_boisar_special,
            'seller': p.seller.username,
            'commission_percent': p.commission_percent,
            'variants': [{'name': v.name, 'value': v.value, 'price_extra': v.price_extra, 'stock': v.stock} for v in p.variants_boisar.all()],
            'message': f'Product Detail - {p.name} - Category {p.category} - ₹{p.price} (₹{p.original_price} {p.discount_percent}% off) - Stock {p.stock} - Sold {p.sold_count} - Rating {p.rating} - Seller {p.seller.username} - Boisar Shop - 10% Commission MRR Extra - E-Commerce Platform'
        })

class FeaturedProductsView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        products = Product.objects.filter(is_featured=True).order_by('-rating')[:10]
        return Response({
            'total': products.count(),
            'products': [{'id': str(p.id), 'name': p.name, 'slug': p.slug, 'price': p.price, 'rating': p.rating, 'sold_count': p.sold_count} for p in products],
            'message': f'Featured Products {products.count()} - Boisar Shop - Best Sellers - Boisar Special - 10% Commission MRR'
        })

class BestSellersView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        products = Product.objects.filter(is_best_seller=True).order_by('-sold_count')[:10]
        return Response({
            'total': products.count(),
            'products': [{'id': str(p.id), 'name': p.name, 'slug': p.slug, 'price': p.price, 'sold_count': p.sold_count, 'is_best_seller': True} for p in products],
            'message': f'Best Sellers {products.count()} - DSA Book 500Q ₹1000 Best Seller MERN Book 5 Projects ₹1500 System Design Book ₹1500 Laptop ₹50000 Bundle ₹9999 Best Seller - Boisar Shop - 10% Commission MRR'
        })

class ProductCreateView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        name = request.data.get('name')
        category = request.data.get('category', 'books')
        description = request.data.get('description', '')
        price = int(request.data.get('price', 1000))
        original_price = int(request.data.get('original_price', 1500))
        stock = int(request.data.get('stock', 100))

        if not name:
            return Response({'success': False, 'message': 'name required - Boisar Shop - Product Create - Seller'}, status=400)

        product = Product.objects.create(
            seller=request.user,
            name=name,
            category=category,
            description=description,
            price=price,
            original_price=original_price,
            stock=stock,
            is_boisar_special=True if request.user.username.startswith('boisar') else False,
        )

        return Response({
            'success': True,
            'product_id': str(product.id),
            'slug': product.slug,
            'name': product.name,
            'price': product.price,
            'message': f'✅ Product Created - ID {str(product.id)[:6]} - {name} - Category {category} - ₹{price} (₹{original_price}) - Stock {stock} - Seller {request.user.username} - Boisar Shop - 10% Commission MRR - E-Commerce Platform - 0 to 1Cr'
        })
