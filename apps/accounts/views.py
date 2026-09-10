from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from .models import UserProfile

class RegisterView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        username = request.data.get('username')
        email = request.data.get('email')
        password = request.data.get('password')
        user_type = request.data.get('user_type', 'buyer')
        phone = request.data.get('phone', '')

        if not all([username, email, password]):
            return Response({'success': False, 'message': 'username email password required - Boisar Shop'}, status=400)

        if User.objects.filter(username=username).exists():
            return Response({'success': False, 'message': f'Username {username} exists - Boisar Shop'}, status=400)

        user = User.objects.create_user(username=username, email=email, password=password)
        profile = UserProfile.objects.create(user=user, user_type=user_type, phone=phone)

        return Response({
            'success': True,
            'user_id': str(profile.id),
            'username': username,
            'user_type': user_type,
            'is_premium': profile.is_premium,
            'message': f'✅ Registered - User {username} - Type {user_type} - Phone {phone} - Boisar Shop - E-Commerce 0 to 1Cr - MRR ₹199 Lifetime Platform + 10% Commission - Welcome to Bharat Shop Boisar Palghar - 0 to 1Cr - Full Stack Skill'
        })

class LoginView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(username=username, password=password)
        if not user:
            return Response({'success': False, 'message': 'Invalid credentials - Boisar Shop'}, status=400)
        login(request, user)
        profile = user.shop_profile_boisar
        return Response({
            'success': True,
            'username': user.username,
            'user_type': profile.user_type,
            'is_premium': profile.is_premium,
            'total_orders': profile.total_orders,
            'total_spent': profile.total_spent,
            'message': f'✅ Login - User {username} - Type {profile.user_type} - Premium {profile.is_premium} - Orders {profile.total_orders} Spent ₹{profile.total_spent} - Boisar Shop - E-Commerce Platform - 0 to 1Cr - Full Stack Skill'
        })

class ProfileView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        p = request.user.shop_profile_boisar
        return Response({
            'username': request.user.username,
            'email': request.user.email,
            'user_type': p.user_type,
            'phone': p.phone,
            'city': p.city,
            'pincode': p.pincode,
            'is_premium': p.is_premium,
            'is_verified_seller': p.is_verified_seller,
            'total_orders': p.total_orders,
            'total_spent': p.total_spent,
            'wallet_balance': p.wallet_balance,
            'message': f'Profile - User {request.user.username} - Type {p.user_type} - Boisar Shop - E-Commerce - 0 to 1Cr'
        })
