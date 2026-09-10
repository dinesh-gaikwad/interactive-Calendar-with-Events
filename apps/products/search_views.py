from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .models import Product, CATEGORIES
from django.db.models import Q

class AdvancedSearchView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        q = request.GET.get('q', '').strip()
        category = request.GET.get('category', '')
        min_price = int(request.GET.get('min_price', 0))
        max_price = int(request.GET.get('max_price', 1000000))
        sort_by = request.GET.get('sort_by', 'sold_count')
        in_stock = request.GET.get('in_stock', '')

        if not q and not category and min_price==0 and max_price==1000000:
            return Response({'success': False, 'message': 'q or category or price required - Eg:?q=DSA Book&category=books&min_price=500&max_price=2000&sort_by=rating - Boisar Shop - Advanced Search Elasticsearch Mock'}, status=400)

        products = Product.objects.all()

        if q:
            products = products.filter(
                Q(name__icontains=q) | Q(description__icontains=q) | Q(category__icontains=q) | Q(seller__username__icontains=q)
            )

        if category:
            products = products.filter(category=category)

        if min_price:
            products = products.filter(price__gte=min_price)
        if max_price < 1000000:
            products = products.filter(price__lte=max_price)

        if in_stock:
            products = products.filter(stock__gt=0)

        # Sorting
        if sort_by == 'price_low':
            products = products.order_by('price')
        elif sort_by == 'price_high':
            products = products.order_by('-price')
        elif sort_by == 'rating':
            products = products.order_by('-rating')
        elif sort_by == 'newest':
            products = products.order_by('-created_at')
        else:
            products = products.order_by('-sold_count')

        total = products.count()
        products = products[:50]

        # Recommendations - Mock AI - In prod use ML + Elasticsearch
        recommendations = []
        if q:
            rec = Product.objects.filter(is_best_seller=True).order_by('-sold_count')[:3]
            for r in rec:
                recommendations.append({'id': str(r.id), 'name': r.name[:60], 'price': r.price, 'reason': f'Because you searched {q[:20]} - Best Seller - Boisar Special - 10% Commission MRR - Boisar Shop', 'score': 0.95})

        return Response({
            'query': q,
            'category': category,
            'min_price': min_price,
            'max_price': max_price,
            'sort_by': sort_by,
            'total_results': total,
            'results_returned': products.count(),
            'products': [{'id': str(p.id), 'name': p.name, 'slug': p.slug, 'category': p.category, 'price': p.price, 'original_price': p.original_price, 'discount_percent': p.discount_percent, 'stock': p.stock, 'sold_count': p.sold_count, 'rating': p.rating, 'is_best_seller': p.is_best_seller, 'is_featured': p.is_featured, 'seller': p.seller.username, 'score': 0.9} for p in products],
            'recommendations': recommendations,
            'facets': {
                'categories': [{'category': c[0], 'count': Product.objects.filter(category=c[0]).count()} for c in CATEGORIES],
                'price_ranges': [{'range': '0-1000', 'count': Product.objects.filter(price__gte=0, price__lte=1000).count()}, {'range': '1000-5000', 'count': Product.objects.filter(price__gte=1000, price__lte=5000).count()}, {'range': '5000-50000', 'count': Product.objects.filter(price__gte=5000, price__lte=50000).count()}],
            },
            'message': f'Advanced Search - Query {q[:40] or "None"} - Category {category or "All"} - Price ₹{min_price} to ₹{max_price} - Sort {sort_by} - In Stock {in_stock or "All"} - Total {total} Results Returned {products.count()} - Recommendations {len(recommendations)} - Facets Categories {len(CATEGORIES)} Price Ranges 3 - Boisar Shop - E-Commerce - Elasticsearch Mock - 100 Products - Books Kits Laptop Merch Bundle ₹9999 Best Seller - 10% Commission MRR - Full Stack Skill - Chat 2/20 - Search Filters'
        })

class SearchSuggestionsView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        q = request.GET.get('q', '').strip().lower()

        if len(q) < 2:
            return Response({'suggestions': [], 'message': 'Enter at least 2 chars - Suggestions - Boisar Shop - E-Commerce - Eg: DSA MERN Laptop Bundle'})

        suggestions = []

        products = Product.objects.filter(name__icontains=q)[:5]
        for p in products:
            suggestions.append({'text': p.name[:60], 'type': 'product', 'category': p.category, 'price': p.price, 'score': 0.9})

        popular = [
            'DSA Book 500 Q ₹1000 Best Seller - Age 18-21 College L3 ₹2L FAANG Prep - Boisar',
            'MERN Book 5 Projects E-commerce Chat App - ₹1500 - Age 18-21 College L3 ₹2L - Boisar Palghar',
            'Laptop Dell i5 16GB 512GB - ₹50000 - Boisar MIDC - 10% Commission - E-Commerce',
            'Bharat Shiksha Bundle Lifetime ₹9999 Best Seller 80% OFF L0-L7 All Age All Subjects - Boisar Special',
            'Arduino Kit 50 Components ₹2000 - Boisar MIDC - 10% Commission - E-Commerce',
            'Bharat Shiksha Hoodie Boisar Legacy ₹1500 Merch - Boisar Palghar',
        ]

        for pop in popular:
            if q in pop.lower():
                suggestions.append({'text': pop[:60], 'type': 'popular', 'score': 0.95})

        suggestions = sorted(suggestions, key=lambda x: x['score'], reverse=True)[:10]

        return Response({
            'query': q,
            'total_suggestions': len(suggestions),
            'suggestions': suggestions,
            'message': f'Search Suggestions - Query {q[:20]} - Total {len(suggestions)} - Products Popular - Boisar Shop - E-Commerce - Suggestions - Elasticsearch Mock - 100 Products - Bundle ₹9999 Best Seller'
        })
