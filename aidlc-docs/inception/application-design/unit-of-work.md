# Units of Work
# PremiumCard Financial Services — Loyalty & Rewards Program

**Decomposition**: 5 units — one per feature cluster
**Sequence**: Dependencies-first (Foundation → Core Customer → Rewards → Analytics → Admin)
**Tests**: Generated per unit alongside code

---

## Unit 1: Foundation

**Description**: The structural backbone of the application — database models, application factory, configuration, authentication system, base UI templates, and seed data. All other units depend on this unit.

**Scope**:
- Flask application factory (`create_app()`)
- Configuration (`config.py`, `run.py`)
- All 7 SQLAlchemy models (User, Transaction, Category, CatalogItem, Redemption, Notification, TierConfig)
- AuthService (registration, login, logout, password reset, session management, RBAC decorator)
- SeedService (database initialization with sample data)
- Auth routes blueprint (`auth_bp`): `/register`, `/login`, `/logout`, `/password-reset`
- Base Jinja2 template (`base.html`) with Bootstrap 5 navbar, flash messages, responsive layout
- Auth templates: `register.html`, `login.html`, `password_reset_request.html`, `password_reset.html`
- `requirements.txt`

**Services**: AuthService, SeedService
**Models**: User, Category, TierConfig, CatalogItem, Transaction, Redemption, Notification (schema only — data via seed)
**Stories**: US-001, US-002, US-003, US-004, US-018, US-019
**Tests**: AuthService unit tests, model tests, seed data validation tests

**Entry point after completion**: Application runs, admin and customer can log in/out, register, reset password. Database seeded with sample data.

---

## Unit 2: Core Customer

**Description**: The primary customer-facing experience — dashboard, transaction management, tier progression, and in-app notifications. Depends on Unit 1 (models, AuthService, base templates).

**Scope**:
- TransactionService (add transaction, get transactions, calculate points, get annual spend, get summary)
- TierService (tier calculation, recalculation, progress tracking, tier benefits)
- NotificationService (create notification, get notifications, notify_welcome, notify_tier_upgrade, notify_milestone)
- Customer routes blueprint (`customer_bp`): `/dashboard`, `/transactions`, `/transactions/add`
- Customer templates: `dashboard.html`, `transactions.html`, `add_transaction.html`
- Tier benefits display (informational)
- Notification feed on dashboard

**Services**: TransactionService, TierService, NotificationService
**Models**: Transaction, TierConfig, Notification (read/write)
**Stories**: US-005, US-006, US-007, US-008, US-009, US-010, US-011
**Tests**: TransactionService unit tests, TierService unit tests, NotificationService unit tests, tier progression integration tests

**Entry point after completion**: Customer can view dashboard with live points/tier/progress, browse and filter transaction history, add simulated transactions, see notifications.

---

## Unit 3: Rewards

**Description**: The rewards catalog and redemption system. Depends on Unit 1 (models, auth) and Unit 2 (points balance, notifications).

**Scope**:
- RewardsService (get catalog items, redeem item, get redemption history, get points balance)
- Customer routes additions to `customer_bp`: `/catalog`, `/catalog/redeem/<item_id>`, `/redemptions`
- Customer templates: `catalog.html`, `catalog_item.html`, `redemptions.html`
- Redemption confirmation flow with points deduction
- Affordability indicator per catalog item

**Services**: RewardsService (+ calls NotificationService for redemption notification)
**Models**: CatalogItem, Redemption (read/write)
**Stories**: US-012, US-013, US-014
**Tests**: RewardsService unit tests, redemption validation tests (insufficient points, inactive item)

**Entry point after completion**: Customer can browse catalog filtered by category, redeem rewards, see points deducted, view redemption history.

---

## Unit 4: Analytics

**Description**: Spending insights and rewards analytics with Chart.js visualizations. Depends on Unit 1 (models, auth) and Unit 2 (transactions, redemptions).

**Scope**:
- AnalyticsService (spending by category, points by month, redemption list)
- REST API blueprint (`api_bp`): `/api/analytics/spending`, `/api/analytics/points`
- Customer routes addition to `customer_bp`: `/analytics`
- Customer template: `analytics.html` with Chart.js pie/bar chart and line chart
- Date range filter (Last 30 days, Last 90 days, Last 12 months, All time)

**Services**: AnalyticsService
**Models**: Transaction, Category, Redemption (read only)
**Stories**: US-015, US-016, US-017
**Tests**: AnalyticsService unit tests, date range filter tests, API endpoint tests

**Entry point after completion**: Customer can view spending by category chart, points earning trend chart, and redemption history list — all with date range filtering.

---

## Unit 5: Admin Portal

**Description**: The complete internal staff portal for program management. Depends on all previous units (all models, all services).

**Scope**:
- AdminService (program overview KPIs, customer list/profile, catalog management, category management)
- Admin routes blueprint (`admin_bp`): all `/admin/*` routes
- Admin templates: `admin/dashboard.html`, `admin/customers.html`, `admin/customer_profile.html`, `admin/catalog.html`, `admin/catalog_form.html`, `admin/categories.html`, `admin/notifications.html`
- REST API additions to `api_bp`: `/api/transactions` (admin view), `/api/notifications`
- Admin-only RBAC enforcement on all admin routes
- Simulated email notification log

**Services**: AdminService (+ delegates to TransactionService for add-on-behalf)
**Models**: All models (read); CatalogItem, Category (write)
**Stories**: US-020, US-021, US-022, US-023, US-024, US-025, US-026, US-027, US-028, US-029, US-030
**Tests**: AdminService unit tests, RBAC enforcement tests, catalog management tests, category multiplier update tests

**Entry point after completion**: Admin can view program overview, manage customers, manage catalog, configure multipliers, view notification log.

---

## Code Organization Strategy

All units contribute to a single Flask application at the workspace root:

```
my-project/                          <- workspace root (application code here)
+-- app/
|   +-- __init__.py                  <- create_app() factory  [Unit 1]
|   +-- extensions.py                <- db, login_manager     [Unit 1]
|   +-- models/
|   |   +-- __init__.py              [Unit 1]
|   |   +-- user.py                  [Unit 1]
|   |   +-- transaction.py           [Unit 1]
|   |   +-- category.py              [Unit 1]
|   |   +-- catalog_item.py          [Unit 1]
|   |   +-- redemption.py            [Unit 1]
|   |   +-- notification.py          [Unit 1]
|   |   +-- tier_config.py           [Unit 1]
|   +-- services/
|   |   +-- __init__.py              [Unit 1]
|   |   +-- auth_service.py          [Unit 1]
|   |   +-- seed_service.py          [Unit 1]
|   |   +-- transaction_service.py   [Unit 2]
|   |   +-- tier_service.py          [Unit 2]
|   |   +-- notification_service.py  [Unit 2]
|   |   +-- rewards_service.py       [Unit 3]
|   |   +-- analytics_service.py     [Unit 4]
|   |   +-- admin_service.py         [Unit 5]
|   +-- routes/
|   |   +-- __init__.py              [Unit 1]
|   |   +-- auth.py                  [Unit 1]
|   |   +-- customer.py              [Units 2, 3, 4]
|   |   +-- admin.py                 [Unit 5]
|   |   +-- api.py                   [Units 4, 5]
|   +-- templates/
|   |   +-- base.html                [Unit 1]
|   |   +-- auth/                    [Unit 1]
|   |   +-- customer/                [Units 2, 3, 4]
|   |   +-- admin/                   [Unit 5]
|   +-- static/
|       +-- css/
|       |   +-- main.css             [Unit 1]
|       +-- js/
|           +-- charts.js            [Unit 4]
+-- instance/
|   +-- premiumcard.db               <- SQLite file (auto-created)
+-- tests/
|   +-- test_auth.py                 [Unit 1]
|   +-- test_transactions.py         [Unit 2]
|   +-- test_tier.py                 [Unit 2]
|   +-- test_notifications.py        [Unit 2]
|   +-- test_rewards.py              [Unit 3]
|   +-- test_analytics.py            [Unit 4]
|   +-- test_admin.py                [Unit 5]
+-- config.py                        [Unit 1]
+-- run.py                           [Unit 1]
+-- requirements.txt                 [Unit 1]
```
