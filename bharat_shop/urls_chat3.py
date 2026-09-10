from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns_chat3 = [
    path('api/analytics/', include('apps.analytics.urls')),
    path('admin-full/', TemplateView.as_view(template_name='admin_full.html'), name='admin-full-view'),
    path('admin-mrr/', TemplateView.as_view(template_name='admin_mrr.html'), name='admin-mrr-view'),
]

# In main urls.py add: from .urls_chat3 import urlpatterns_chat3; urlpatterns += urlpatterns_chat3
# Chat 3/20 - Admin Panel Full + Analytics MRR + Seller Analytics + Product User Analytics + Deployment GKE Monitoring - 60 Files - 8300 Lines - 15% Done - Boisar Shop - E-Commerce 0 to 1Cr - Full Stack Skill - MRR ₹3.39L to ₹50Cr - Boisar Legacy
