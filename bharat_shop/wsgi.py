"""WSGI config for bharat_shop project."""
import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bharat_shop.settings')

application = get_wsgi_application()
