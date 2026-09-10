from django.urls import path
from .views import RegisterView, LoginView, ProfileView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='shop-register-boisar'),
    path('login/', LoginView.as_view(), name='shop-login-boisar'),
    path('profile/', ProfileView.as_view(), name='shop-profile-boisar'),
]
