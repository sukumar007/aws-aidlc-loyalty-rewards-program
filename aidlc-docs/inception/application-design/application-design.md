# Application Design — Consolidated
# PremiumCard Financial Services — Loyalty & Rewards Program

---

## 1. Architecture Summary

**Pattern**: Flask Monolith with Service Layer
**Tech Stack**: Python Flask + SQLAlchemy + SQLite + Jinja2 + Bootstrap 5 + Chart.js
**Deployment**: Fully local, single process, no external dependencies

The application follows a three-layer architecture:
- **Route Layer** (Flask Blueprints) — HTTP handling, form parsing, redirects
- **Service Layer** — All business logic and orchestration
- **Data Layer** — SQLAlchemy ORM models + SQLite

---

## 2. Components

See full detail: `components.md`

| Component | Type | Purpose |
|---|---|---|
| Auth Component | Route + Service | Registration, login, logout, password reset, RBAC |
| Customer Dashboard | Route + Service | Points, tier, progress, recent transactions, notifications |
| Transaction Component | Route + Service | Transaction history, filtering, add transaction, points calc |
| Rewards Catalog Component | Route + Service | Catalog browsing, redemption processing, redemption history |
| Analytics Component | Route + Service | Spending charts, points trend, date range filtering |
| Notification Component | Service | In-app notifications, simulated email log |
| Admin Component | Route + Service | Program overview, customer mgmt, catalog mgmt, category config |
| Data Models Component | Models | SQLAlchemy ORM: User, Transaction, Category, CatalogItem, Redemption, Notification, TierConfig |
| Seed Data Component | Service | Database initialization with sample data |

---

## 3. Service Layer

See full detail: `services.md`

| Service | File | Key Responsibility |
|---|---|---|
| AuthService | `app/services/auth_service.py` | User identity, sessions, password hashing |
| TransactionService | `app/services/transaction_service.py` | Transaction CRUD, points calculation |
| TierService | `app/services/tier_service.py` | Tier calculation, progress tracking |
| RewardsService | `app/services/rewards_service.py` | Catalog browsing, redemption processing |
| NotificationService | `app/services/notification_service.py` | Notification creation, email simulation |
| AnalyticsService | `app/services/analytics_service.py` | Spending and points aggregation |
| AdminService | `app/services/admin_service.py` | Program management, KPI aggregation |
| SeedService | `app/services/seed_service.py` | Database seeding on first run |

---

## 4. Component Methods

See full detail: `component-methods.md`

Key method signatures by service:

**AuthService**: `register_user()`, `authenticate_user()`, `logout_user()`, `generate_reset_token()`, `validate_reset_token()`, `reset_password()`, `get_current_user()`, `require_role()`

**TransactionService**: `add_transaction()`, `get_transactions()`, `calculate_points()`, `get_annual_spend()`, `get_transaction_summary()`

**TierService**: `get_tier_for_spend()`, `recalculate_user_tier()`, `get_tier_progress()`, `get_all_tiers()`, `get_tier_benefits()`

**RewardsService**: `get_catalog_items()`, `get_catalog_item()`, `redeem_item()`, `get_redemption_history()`, `get_user_points_balance()`

**NotificationService**: `create_notification()`, `get_notifications()`, `notify_tier_upgrade()`, `notify_milestone()`, `notify_redemption()`, `notify_welcome()`, `get_all_notifications_log()`

**AnalyticsService**: `get_spending_by_category()`, `get_points_by_month()`, `get_redemption_list()`

**AdminService**: `get_program_overview()`, `get_all_customers()`, `get_customer_profile()`, `add_catalog_item()`, `update_catalog_item()`, `toggle_catalog_item()`, `get_categories()`, `update_category_multiplier()`

---

## 5. Component Dependencies

See full detail: `component-dependency.md`

**Key dependency rules**:
- NotificationService has no upstream service dependencies — safe to call from anywhere
- AnalyticsService has no upstream service dependencies — reads models directly
- TransactionService → TierService → TransactionService (read-only `get_annual_spend`) — circular dependency resolved via read-only path
- All services access database through SQLAlchemy ORM only
- Route handlers never access `db.session` directly

---

## 6. Flask Blueprint Structure

| Blueprint | URL Prefix | Covers |
|---|---|---|
| `auth_bp` | `/` | `/register`, `/login`, `/logout`, `/password-reset` |
| `customer_bp` | `/` | `/dashboard`, `/transactions`, `/catalog`, `/redemptions`, `/analytics` |
| `admin_bp` | `/admin` | `/admin/dashboard`, `/admin/customers`, `/admin/catalog`, `/admin/categories`, `/admin/notifications` |
| `api_bp` | `/api` | `/api/transactions`, `/api/catalog`, `/api/analytics/*`, `/api/notifications` |

---

## 7. Data Models Summary

| Model | Primary Fields | Key Relationships |
|---|---|---|
| User | id, email, password_hash, first_name, last_name, role, points_balance, current_tier, created_at | → Transactions, Redemptions, Notifications |
| Transaction | id, user_id, merchant, amount, category_id, points_earned, date | → User, Category |
| Category | id, name, multiplier | → Transactions |
| CatalogItem | id, name, description, category, points_cost, is_active | → Redemptions |
| Redemption | id, user_id, catalog_item_id, points_spent, redeemed_at | → User, CatalogItem |
| Notification | id, user_id, type, message, email_subject, email_body, created_at | → User |
| TierConfig | id, name, min_spend, max_spend, benefits_json | standalone |

---

## 8. Project Directory Structure

```
my-project/
+-- app/
|   +-- __init__.py              (create_app factory)
|   +-- models/                  (SQLAlchemy ORM models)
|   +-- services/                (business logic layer)
|   +-- routes/                  (Flask blueprints)
|   +-- templates/               (Jinja2 HTML templates)
|   +-- static/                  (CSS, JS assets)
+-- instance/
|   +-- premiumcard.db           (SQLite file)
+-- config.py
+-- run.py
+-- requirements.txt
```
