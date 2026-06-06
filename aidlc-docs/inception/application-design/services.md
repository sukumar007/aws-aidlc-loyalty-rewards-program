# Services
# PremiumCard Financial Services — Loyalty & Rewards Program

---

## Service Layer Overview

The service layer sits between Flask route handlers and SQLAlchemy models. Route handlers are thin — they handle HTTP concerns (request parsing, response formatting, redirects) and delegate all business logic to services.

```
Flask Route Handler
        |
        | calls
        v
   Service Layer          (business logic, orchestration, validation)
        |
        | queries/mutates
        v
  SQLAlchemy Models       (data persistence)
        |
        v
   SQLite Database
```

**Principle**: No business logic in route handlers. No direct model access from templates.

---

## Service: AuthService

**File**: `app/services/auth_service.py`

**Orchestration**:
- Registration flow: validate inputs → check email uniqueness → hash password → create User → call `NotificationService.notify_welcome()` → return user
- Login flow: find user by email → verify password hash → set session → return user
- Password reset flow: find user → generate token → store token with expiry → return token (displayed in UI)
- Token validation: find token → check expiry → return associated user

**Dependencies**:
- `User` model (read/write)
- `NotificationService` (notify_welcome on registration)
- Flask `session` (read/write)
- `werkzeug.security` (password hashing)
- `secrets` module (reset token generation)

---

## Service: TransactionService

**File**: `app/services/transaction_service.py`

**Orchestration**:
- Add transaction flow: validate inputs → fetch category multiplier → calculate points → create Transaction → update user points balance → call `TierService.recalculate_user_tier()` → check milestone → call `NotificationService.notify_milestone()` if threshold crossed → return transaction
- Get transactions flow: build query with filters → paginate → return results

**Dependencies**:
- `Transaction` model (read/write)
- `Category` model (read — for multiplier)
- `User` model (write — points balance update)
- `TierService` (recalculate tier after transaction)
- `NotificationService` (milestone notifications)

---

## Service: TierService

**File**: `app/services/tier_service.py`

**Orchestration**:
- Recalculate tier flow: get annual spend via `TransactionService.get_annual_spend()` → find matching TierConfig → compare to user's current tier → if changed, update user tier → call `NotificationService.notify_tier_upgrade()` → return new tier
- Tier progress flow: get annual spend → find current tier → find next tier → calculate percentage → return progress dict

**Dependencies**:
- `TierConfig` model (read)
- `User` model (read/write — tier field)
- `TransactionService` (get_annual_spend)
- `NotificationService` (notify_tier_upgrade)

**Note**: TierService and TransactionService have a coordinated dependency. TransactionService calls TierService after adding a transaction. TierService calls TransactionService only for spend aggregation — not for transaction creation. This avoids circular dependency.

---

## Service: RewardsService

**File**: `app/services/rewards_service.py`

**Orchestration**:
- Redeem flow: fetch catalog item → validate item is active → fetch user points balance → validate sufficient balance → deduct points from user → create Redemption record → call `NotificationService.notify_redemption()` → return redemption
- Catalog browse flow: query active items → apply category filter → return list

**Dependencies**:
- `CatalogItem` model (read)
- `Redemption` model (write)
- `User` model (write — points balance deduction)
- `NotificationService` (notify_redemption)

---

## Service: NotificationService

**File**: `app/services/notification_service.py`

**Orchestration**:
- All notify_* methods: compose message and email content → create Notification record → return
- No external calls — purely creates Notification records

**Dependencies**:
- `Notification` model (write)

**Note**: NotificationService has no upstream service dependencies, making it safe to call from any other service without circular dependency risk.

---

## Service: AnalyticsService

**File**: `app/services/analytics_service.py`

**Orchestration**:
- Spending by category: query transactions for user + date range → group by category → sum amounts → return list of {category, total, percentage}
- Points by month: query transactions for user + date range → group by month → sum points → return list of {month, points}

**Dependencies**:
- `Transaction` model (read)
- `Category` model (read — for category names)
- `Redemption` model (read — for redemption list)

---

## Service: AdminService

**File**: `app/services/admin_service.py`

**Orchestration**:
- Program overview: aggregate across User, Transaction, Redemption, Notification models → return KPI dict
- Customer profile: fetch user → fetch transactions → fetch redemptions → fetch notifications → return combined dict
- Catalog management: delegate to CatalogItem model operations
- Category management: delegate to Category model operations

**Dependencies**:
- `User` model (read)
- `Transaction` model (read)
- `Redemption` model (read)
- `Notification` model (read)
- `CatalogItem` model (read/write)
- `Category` model (read/write)
- `TransactionService` (add_transaction on behalf of customer)

---

## Service: SeedService

**File**: `app/services/seed_service.py`

**Orchestration**:
- Check if seeded → if not: create TierConfigs → create Categories → create admin User → create sample customer Users → create Transactions for each customer → create CatalogItems → trigger tier recalculation for each seeded customer

**Dependencies**:
- All models (write)
- `TierService` (recalculate tiers for seeded customers)
- `TransactionService` (calculate points for seeded transactions)

---

## Flask Blueprint Structure

| Blueprint | Prefix | Handles |
|---|---|---|
| `auth_bp` | `/` | register, login, logout, password-reset |
| `customer_bp` | `/` | dashboard, transactions, catalog, redemptions, analytics |
| `admin_bp` | `/admin` | admin dashboard, customers, catalog mgmt, categories, notifications |
| `api_bp` | `/api` | REST API endpoints for Chart.js and dynamic UI |

---

## Request/Response Flow Example: Add Transaction

```
POST /transactions/add
        |
        v
customer_bp route handler
  - parse form data (merchant, amount, category_id, date)
  - validate CSRF token
  - call TransactionService.add_transaction(user_id, ...)
        |
        v
TransactionService.add_transaction()
  - validate inputs
  - fetch Category (get multiplier)
  - calculate points = amount * multiplier
  - create Transaction record
  - update User.points_balance
  - call TierService.recalculate_user_tier(user_id)
  - check milestone thresholds
  - call NotificationService.notify_milestone() if crossed
  - return Transaction
        |
        v
route handler
  - flash success message
  - redirect to /transactions
```
