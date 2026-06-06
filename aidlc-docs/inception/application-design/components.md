# Application Components
# PremiumCard Financial Services — Loyalty & Rewards Program

---

## Component Overview

The application is structured as a Flask monolith with clearly separated logical components. Each component owns a specific business domain and exposes a service interface consumed by Flask route handlers.

```
+------------------+     +------------------+     +------------------+
|   Auth Component |     | Customer Component|     | Admin Component  |
|  Registration    |     | Dashboard         |     | Overview         |
|  Login/Logout    |     | Transactions      |     | Customer Mgmt    |
|  Password Reset  |     | Analytics         |     | Catalog Mgmt     |
|  Session Mgmt    |     | Notifications     |     | Category Config  |
+------------------+     +------------------+     +------------------+
         |                        |                        |
         +------------------------+------------------------+
                                  |
                    +-------------+-------------+
                    |      Service Layer         |
                    |  AuthService               |
                    |  TransactionService        |
                    |  RewardsService            |
                    |  TierService               |
                    |  NotificationService       |
                    |  AnalyticsService          |
                    |  AdminService              |
                    +----------------------------+
                                  |
                    +-------------+-------------+
                    |      Data Layer            |
                    |  SQLAlchemy Models         |
                    |  User, Transaction         |
                    |  Category, CatalogItem     |
                    |  Redemption, Notification  |
                    |  TierConfig                |
                    +----------------------------+
```

---

## Component 1: Auth Component

**Purpose**: Manages all user identity and session lifecycle operations for both Customer and Admin roles.

**Responsibilities**:
- User registration with validation
- Login authentication and session creation
- Logout and session invalidation
- Password reset token generation and validation (simulated)
- Role-based access control (customer vs admin)
- Login brute-force protection (attempt tracking)

**Interfaces**:
- `GET/POST /register` — Registration form and submission
- `GET/POST /login` — Login form and submission
- `GET /logout` — Session invalidation
- `GET/POST /password-reset` — Reset request and token form
- `GET/POST /password-reset/<token>` — New password form

**Owns**: User model, session state, password hashing, reset tokens

---

## Component 2: Customer Dashboard Component

**Purpose**: Provides the primary customer-facing view aggregating points, tier, progress, recent transactions, and notifications.

**Responsibilities**:
- Display current points balance
- Display current tier and tier benefits
- Display tier progress bar toward next tier threshold
- Display 5 most recent transactions
- Display in-app notification feed
- Display monthly and YTD points summary

**Interfaces**:
- `GET /dashboard` — Customer dashboard view

**Owns**: Dashboard aggregation logic, tier progress calculation display

---

## Component 3: Transaction Component

**Purpose**: Manages all transaction recording, retrieval, and filtering for customers.

**Responsibilities**:
- Display full transaction history with pagination
- Filter transactions by category and date range
- Add new simulated transactions (customer self-service)
- Calculate points earned per transaction using category multiplier
- Trigger tier recalculation after each new transaction
- Trigger notification generation for milestones

**Interfaces**:
- `GET /transactions` — Transaction history with filters
- `POST /transactions/add` — Add new transaction
- `GET /api/transactions` — REST API: paginated transaction list

**Owns**: Transaction creation, points calculation per transaction

---

## Component 4: Rewards Catalog Component

**Purpose**: Manages the customer-facing rewards catalog browsing and redemption workflow.

**Responsibilities**:
- Display active catalog items with category filtering
- Show affordability status per item based on customer balance
- Process redemption requests with points deduction
- Validate sufficient balance before redemption
- Display redemption history

**Interfaces**:
- `GET /catalog` — Browse rewards catalog
- `POST /catalog/redeem/<item_id>` — Submit redemption
- `GET /redemptions` — Redemption history
- `GET /api/catalog` — REST API: catalog items list

**Owns**: Redemption processing, catalog browsing logic

---

## Component 5: Analytics Component

**Purpose**: Provides spending insights and rewards analytics for customers.

**Responsibilities**:
- Aggregate spending by category for chart data
- Aggregate points earned over time for trend chart
- Support date range filtering (30d, 90d, 12m, all time)
- Provide redemption history list on analytics page

**Interfaces**:
- `GET /analytics` — Analytics dashboard view
- `GET /api/analytics/spending` — REST API: spending by category data
- `GET /api/analytics/points` — REST API: points earning history data

**Owns**: Analytics aggregation and data preparation for Chart.js

---

## Component 6: Notification Component

**Purpose**: Generates, stores, and serves in-app notifications and simulated email log entries.

**Responsibilities**:
- Generate notifications on: tier upgrade, points milestone, successful redemption, welcome on registration
- Store notifications per customer
- Serve notification feed for customer dashboard
- Generate simulated email log entries for admin review

**Interfaces**:
- `GET /api/notifications` — REST API: customer notification feed
- `GET /admin/notifications` — Admin simulated email log view

**Owns**: Notification creation rules, notification storage, email simulation

---

## Component 7: Admin Component

**Purpose**: Provides the internal staff portal for program management across all domains.

**Sub-components**:

### 7a: Admin Dashboard
- Program-wide KPI aggregation (total customers, points issued, redemptions, tier distribution, top categories)
- `GET /admin/dashboard`

### 7b: Customer Management
- Customer list with search/filter
- Individual customer profile view (transactions, redemptions, notifications)
- Add transaction on behalf of customer
- `GET /admin/customers`, `GET /admin/customers/<id>`, `POST /admin/customers/<id>/transactions`

### 7c: Catalog Management
- View all catalog items (including inactive)
- Add new catalog item
- Edit existing catalog item
- Activate/deactivate catalog item
- `GET /admin/catalog`, `POST /admin/catalog/add`, `POST /admin/catalog/<id>/edit`, `POST /admin/catalog/<id>/toggle`

### 7d: Category Configuration
- View all categories with current multipliers
- Update category multiplier
- `GET /admin/categories`, `POST /admin/categories/<id>/update`

**Owns**: Admin-only views, program management operations

---

## Component 8: Data Models Component

**Purpose**: Defines all SQLAlchemy ORM models and database schema.

**Models**:

| Model | Key Fields | Relationships |
|---|---|---|
| User | id, email, password_hash, first_name, last_name, role, created_at | has many Transactions, Redemptions, Notifications |
| Transaction | id, user_id, merchant, amount, category_id, points_earned, date | belongs to User, Category |
| Category | id, name, multiplier | has many Transactions |
| CatalogItem | id, name, description, category, points_cost, is_active | has many Redemptions |
| Redemption | id, user_id, catalog_item_id, points_spent, redeemed_at | belongs to User, CatalogItem |
| Notification | id, user_id, type, message, email_subject, email_body, created_at | belongs to User |
| TierConfig | id, name, min_spend, max_spend, benefits | standalone config table |

**Interfaces**: SQLAlchemy ORM — accessed exclusively through service layer

---

## Component 9: Seed Data Component

**Purpose**: Initializes the database with sample data on first run.

**Responsibilities**:
- Create 1 admin account with known credentials
- Create 3–5 sample customers across different tiers
- Create 10–20 transactions per sample customer across multiple categories
- Create 10+ catalog items (5 cashback, 5+ travel)
- Create tier configuration records (Bronze, Silver, Gold, Platinum)
- Create category records with default multipliers

**Interfaces**: Called once at application startup if database is empty

**Owns**: All seed data definitions and initialization logic
