# Code Summary — Unit 1: Foundation
# PremiumCard Financial Services — Loyalty & Rewards Program

## Files Created

### Configuration & Entry Point
- `requirements.txt` — pinned dependencies (Flask, SQLAlchemy, Login, WTF, Bcrypt, pytest)
- `config.py` — DevelopmentConfig, TestingConfig, ProductionConfig
- `run.py` — application entry point

### Application Core
- `app/__init__.py` — create_app() factory with blueprint registration, db init, seeding
- `app/extensions.py` — db, login_manager, bcrypt, csrf extension instances

### Models (7 files)
- `app/models/__init__.py` — imports all models
- `app/models/user.py` — User with brute-force fields, Flask-Login mixin
- `app/models/category.py` — Category with multiplier
- `app/models/tier_config.py` — TierConfig with JSON benefits
- `app/models/catalog_item.py` — CatalogItem schema
- `app/models/transaction.py` — Transaction schema
- `app/models/redemption.py` — Redemption schema
- `app/models/notification.py` — Notification schema

### Services (2 files)
- `app/services/__init__.py`
- `app/services/auth_service.py` — register, login, logout, reset token, RBAC decorator
- `app/services/seed_service.py` — idempotent seeding: 1 admin, 5 customers, 7 categories, 4 tiers, 11 catalog items

### Routes (4 blueprints)
- `app/routes/__init__.py`
- `app/routes/auth.py` — /register, /login, /logout, /password-reset, /password-reset/<token>
- `app/routes/customer.py` — stub + /dashboard (extended in Units 2-4)
- `app/routes/admin.py` — stub + /admin/dashboard (extended in Unit 5)
- `app/routes/api.py` — stub (extended in Units 4-5)

### Templates (9 files)
- `app/templates/base.html` — Bootstrap 5 navbar, flash messages, Chart.js CDN
- `app/templates/auth/register.html`
- `app/templates/auth/login.html`
- `app/templates/auth/password_reset_request.html`
- `app/templates/auth/password_reset.html`
- `app/templates/errors/403.html`
- `app/templates/errors/404.html`
- `app/templates/errors/500.html`

### Static Assets
- `app/static/css/main.css` — navy/gold design system, tier badges, responsive components

### Tests (2 files)
- `tests/conftest.py` — app, db, client fixtures with in-memory SQLite
- `tests/test_auth.py` — 14 tests covering registration, login, brute-force, password reset, routes

## Stories Implemented
- [x] US-001: Customer Registration
- [x] US-002: Customer Login
- [x] US-003: Customer Logout
- [x] US-004: Password Reset
- [x] US-018: Admin Login
- [x] US-019: Admin Logout

## To Run
```bash
pip install -r requirements.txt
python run.py
```
App available at http://localhost:5000

Admin credentials: admin@premiumcard.com / Admin1234!
Sample customer: emma.johnson@example.com / Customer1!
