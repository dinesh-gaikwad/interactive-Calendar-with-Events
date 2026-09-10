from django.core.management.base import BaseCommand
from django.core.management import call_command

class Command(BaseCommand):
    help = 'Seed All Till Chat 3 - 60 Files - 8300 Lines - Admin MRR Analytics GKE - Boisar Shop'

    def handle(self, *args, **kwargs):
        call_command('seed_shop')
        call_command('seed_chat2')
        call_command('seed_chat3')
        self.stdout.write(self.style.SUCCESS('✅ All Seeded Till Chat 3 - 60 Files - 8300 Lines - 15% Done - Boisar Shop - E-Commerce - 0 to 1Cr - Full Stack Skill - MRR ₹3,39,000 Profit ₹3,36,427/mo Render $31/mo 1M $2000/mo GKE Profit ₹21,44,000/mo - Admin Panel Full + Analytics MRR + Seller Analytics + Product User Analytics + Deployment GKE Monitoring - Boisar Legacy - 15% Done'))
### TEST CHAT 3
