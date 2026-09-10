# Bharat Shop — E-Commerce Platform (Django + DRF)

A Django REST Framework backend for a multi-vendor e-commerce platform, assembled
from a 3-part AI-generated build log (accounts, products, cart, orders, payments,
reviews, search, order tracking, seller dashboard, analytics/admin).

This is a **demo / learning-project scaffold** — functional and runnable locally,
but not production-hardened (see "Known limitations" below before deploying it
anywhere real).

## What's included

- **Accounts** — register/login/profile (Django session auth), buyer/seller/admin user types
- **Products** — catalog, categories, variants, featured & best-seller listings
- **Cart & Wishlist**
- **Orders** — creation, tracking timeline (mocked courier integration)
- **Payments** — Razorpay order creation + signature verification (mocked for local dev), coupon engine
- **Reviews** — ratings, verified-purchase flag, helpful votes
- **Search** — filterable/sortable product search with facets (mocked "Elasticsearch")
- **Seller dashboard** — per-seller sales/stock summary
- **Analytics** — sales/product/seller analytics + an MRR dashboard
- Server-rendered template pages (`shop_home.html`, `checkout.html`, `product_detail.html`, etc.) with plain JS/fetch calling the API
- Deployment configs: `Dockerfile`, `render.yaml` (Render.com), `k8s/` (GKE-style Deployment/Service/HPA + a monitoring stub)

## Quickstart

```bash
python3 -m venv venv
source venv/bin/activate         # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env             # then edit SECRET_KEY etc. if you like

python manage.py migrate
python manage.py seed_shop       # sample products + a seller/buyer login
python manage.py seed_chat2      # coupons + sample reviews
python manage.py seed_chat3      # analytics sample data
# or just: python manage.py all_seed_chat3

python manage.py runserver
```

Then visit:
- `http://localhost:8000/` — storefront
- `http://localhost:8000/search/` — advanced search
- `http://localhost:8000/checkout/` — checkout flow
- `http://localhost:8000/admin-mrr/` — MRR dashboard
- `http://localhost:8000/admin/` — Django admin
- `http://localhost:8000/health/` — health check JSON

Seeded demo logins (from `seed_shop`): `boisar_seller` / `boisar123` (seller),
`boisar_buyer` / `boisar123` (buyer).

## Project layout

```
bharat_shop/          # Django project (settings, root urls, wsgi/asgi)
apps/
  accounts/           # auth + user profile
  products/           # catalog + search
  cart/               # cart + wishlist
  orders/             # orders + tracking
  payments/           # Razorpay + coupons
  reviews/
  sellers/            # seller dashboard
  analytics/          # sales/product/seller analytics, admin dashboards
  core/               # health check + seed management commands
templates/            # server-rendered HTML pages
scripts/              # standalone test/utility scripts (not manage.py commands)
k8s/                  # Kubernetes manifests
render.yaml           # Render.com deploy config
Dockerfile
```

Run the seed data locally with SQLite (the default) — no Postgres/Redis needed
for development. `requirements.txt` includes Postgres/Redis/Celery/GCS packages
for when you're ready to point it at real infrastructure.

## Known limitations (read before using this beyond a demo)

- **Payment verification is mocked.** `apps/payments/views.py` accepts a
  hardcoded test signature for local testing — swap in real HMAC verification
  against Razorpay's webhook secret before handling real money.
- **Search is a simple ORM filter**, not a real Elasticsearch integration —
  fine for a few hundred products, won't scale as-is.
- **`ALLOWED_HOSTS = ['*']`, `DEBUG` defaults to `True`, and `CORS_ALLOW_ALL_ORIGINS = True`**
  in `settings.py` — tighten all three before deploying anywhere public.
- **`SECRET_KEY` has a hardcoded default** in settings — the `.env` /
  `SECRET_KEY` env var overrides it, make sure you set a real one in production.
- Order tracking, courier integration ("Shiprocket/Delhivery"), and some
  analytics numbers are illustrative/mocked rather than wired to real services.
- No automated test suite — `scripts/test_chat2.py` and `scripts/test_chat3.py`
  are manual smoke-check scripts you run by hand (`python scripts/test_chat2.py`
  after seeding), not pytest/unittest suites.

## Deploying

- **Render**: `render.yaml` defines a web service + Postgres + Redis. Push to a
  connected repo and Render will pick it up.
- **Kubernetes**: `k8s/deployment.yaml` has a Deployment, Service, and HPA;
  `k8s/monitoring.yaml` has a basic Prometheus/Grafana scrape stub. Both expect
  a `bharat-shop-secrets` Secret with `secret-key`, `database-url`,
  `razorpay-key-id`, `razorpay-key-secret`, `redis-url`.
- **Docker**: `docker build -t bharat-shop . && docker run -p 8000:8000 bharat-shop`
