# Requirements Document
# PremiumCard Financial Services — Loyalty & Rewards Program

## Intent Analysis Summary

| Attribute | Value |
|---|---|
| **User Request** | Build a comprehensive loyalty & rewards web application for PremiumCard Financial Services |
| **Request Type** | New Project (Greenfield) |
| **Scope Estimate** | System-wide — full-stack web application |
| **Complexity Estimate** | Complex — multiple user roles, business rules, analytics, auth, catalog, tier system |
| **Tech Stack** | Python Flask + SQLAlchemy + SQLite (file-based, local, no external dependencies) |
| **Security Extension** | Disabled — prototype/demo-grade enforcement |

---

## 1. Functional Requirements

### 1.1 User Roles & Access

| ID | Requirement |
|---|---|
| FR-01 | The system SHALL support two user roles: **Customer** (cardholder) and **Admin** (internal staff) |
| FR-02 | Customers SHALL be able to register, log in, and log out |
| FR-03 | Admins SHALL be able to log in and log out using pre-seeded admin credentials |
| FR-04 | Customers SHALL only access their own data |
| FR-05 | Admins SHALL have access to all customer accounts and program management features |

### 1.2 Authentication & Session Management

| ID | Requirement |
|---|---|
| FR-06 | The system SHALL support full authentication: registration, login, password reset, and session management |
| FR-07 | Registration SHALL collect: first name, last name, email, password |
| FR-08 | Login SHALL use email + password |
| FR-09 | Password reset SHALL be simulated (display reset token/link in UI, no actual email sending) |
| FR-10 | Sessions SHALL expire after inactivity and be invalidated on logout |

### 1.3 Customer Dashboard

| ID | Requirement |
|---|---|
| FR-11 | Customers SHALL see a dashboard displaying: current points balance, current tier, tier progress, and recent transactions |
| FR-12 | The dashboard SHALL display a summary of points earned this month and year-to-date |
| FR-13 | The dashboard SHALL show the customer's current tier (Bronze, Silver, Gold, Platinum) with visual indicator |
| FR-14 | The dashboard SHALL show progress toward the next tier based on annual spend |

### 1.4 Transaction Management

| ID | Requirement |
|---|---|
| FR-15 | The system SHALL support simulated transactions: pre-loaded sample data + ability to add new transactions via UI |
| FR-16 | Each transaction SHALL have: date, merchant name, amount, spending category, points earned |
| FR-17 | Points earned per transaction SHALL be calculated as: `amount × category_multiplier` (rounded to nearest integer) |
| FR-18 | Customers SHALL be able to view their full transaction history with filtering by date and category |
| FR-19 | Admins SHALL be able to add transactions on behalf of any customer |

### 1.5 Spending Categories & Point Multipliers

| ID | Requirement |
|---|---|
| FR-20 | The system SHALL support 7 spending categories: Dining, Travel, Groceries, Gas, Shopping, Entertainment, Healthcare |
| FR-21 | Each category SHALL have a configurable point multiplier between 1x and 3x |
| FR-22 | Default multipliers SHALL be: Dining 3x, Travel 3x, Groceries 2x, Gas 2x, Shopping 1.5x, Entertainment 2x, Healthcare 1x |
| FR-23 | Admins SHALL be able to update category multipliers |

### 1.6 Tier Progression System

| ID | Requirement |
|---|---|
| FR-24 | The system SHALL support 4 tiers: Bronze, Silver, Gold, Platinum |
| FR-25 | Tier SHALL be determined by total annual spend (calendar year) |
| FR-26 | Tier thresholds SHALL be: Bronze $0–$4,999, Silver $5,000–$14,999, Gold $15,000–$29,999, Platinum $30,000+ |
| FR-27 | Tier benefits SHALL be displayed as informational content (no automatic multiplier enforcement) |
| FR-28 | Each tier page SHALL list the benefits associated with that tier |

### 1.7 Rewards Catalog & Redemption

| ID | Requirement |
|---|---|
| FR-29 | The system SHALL include a rewards catalog with two redemption categories: **Cashback** and **Travel** (flights, hotels) |
| FR-30 | Each catalog item SHALL have: name, description, category, points cost, and availability status |
| FR-31 | Customers SHALL be able to browse the catalog filtered by category |
| FR-32 | Customers SHALL be able to submit a redemption request for any available catalog item they have sufficient points for |
| FR-33 | Redemption SHALL deduct the corresponding points from the customer's balance |
| FR-34 | Customers SHALL be able to view their redemption history |
| FR-35 | Admins SHALL be able to add, edit, and deactivate catalog items |

### 1.8 Analytics & Reporting

| ID | Requirement |
|---|---|
| FR-36 | Customers SHALL see a spending analytics page with: spending by category (chart), points earning history (chart), redemption history list |
| FR-37 | The analytics page SHALL support date range filtering (last 30 days, last 90 days, last 12 months, all time) |
| FR-38 | Admins SHALL see a program overview dashboard: total customers, total points issued, total redemptions, top categories by spend |

### 1.9 Notifications

| ID | Requirement |
|---|---|
| FR-39 | The system SHALL include an in-app notification feed visible on the customer dashboard |
| FR-40 | Notifications SHALL be generated for: tier upgrade, milestone points reached (e.g. 1,000 / 5,000 / 10,000 points), successful redemption |
| FR-41 | The system SHALL simulate email notifications by displaying the email content in a "Simulated Email Log" section visible to admins |

### 1.10 Admin Management

| ID | Requirement |
|---|---|
| FR-42 | Admins SHALL be able to view a list of all customers with their tier, points balance, and join date |
| FR-43 | Admins SHALL be able to view any individual customer's full profile, transactions, and redemptions |
| FR-44 | Admins SHALL be able to manage the rewards catalog (add, edit, deactivate items) |
| FR-45 | Admins SHALL be able to update category multipliers |
| FR-46 | Admins SHALL see the simulated email notification log |

### 1.11 Sample / Seed Data

| ID | Requirement |
|---|---|
| FR-47 | The system SHALL be pre-loaded with 3–5 sample customers spanning different tiers |
| FR-48 | Each sample customer SHALL have 10–20 pre-loaded transactions across multiple categories |
| FR-49 | The rewards catalog SHALL be pre-loaded with at least 10 items (5 cashback, 5 travel) |
| FR-50 | One admin account SHALL be pre-seeded with known credentials |

---

## 2. Non-Functional Requirements

### 2.1 Technology Stack

| ID | Requirement |
|---|---|
| NFR-01 | Backend: Python Flask web framework |
| NFR-02 | ORM: SQLAlchemy with SQLite file-based database |
| NFR-03 | Frontend: Jinja2 server-side templates + REST API endpoints (hybrid approach) |
| NFR-04 | The application SHALL run fully locally with no external dependencies or cloud infrastructure |
| NFR-05 | All dependencies SHALL be installable via `pip install -r requirements.txt` |

### 2.2 UI/UX & Design

| ID | Requirement |
|---|---|
| NFR-06 | Visual style: Professional/Corporate — clean, minimal, business-focused |
| NFR-07 | The application SHALL be responsive and work on both desktop and mobile browsers |
| NFR-08 | CSS framework: Bootstrap 5 (CDN) for responsive layout and components |
| NFR-09 | Charts SHALL use Chart.js (CDN) for spending analytics visualizations |
| NFR-10 | The UI SHALL use a consistent color palette: navy/dark blue primary, white background, gold accent for tier indicators |

### 2.3 Performance

| ID | Requirement |
|---|---|
| NFR-11 | Page load time SHALL be under 2 seconds for all views with up to 1,000 customers |
| NFR-12 | The application SHALL support up to 1,000 concurrent customer accounts |

### 2.4 Reliability & Maintainability

| ID | Requirement |
|---|---|
| NFR-13 | The application SHALL use Flask application factory pattern for maintainability |
| NFR-14 | Business logic SHALL be separated from route handlers (service layer) |
| NFR-15 | Database models SHALL be defined using SQLAlchemy declarative base |

### 2.5 Data Persistence

| ID | Requirement |
|---|---|
| NFR-16 | Data SHALL persist between application restarts (SQLite file-based) |
| NFR-17 | Database migrations SHALL be handled via Flask-Migrate or manual schema initialization on first run |

---

## 3. User Scenarios

### 3.1 Customer Scenarios

| Scenario | Description |
|---|---|
| SC-01 | New customer registers, logs in, sees empty dashboard with Bronze tier |
| SC-02 | Customer views transaction history, sees points earned per transaction |
| SC-03 | Customer browses rewards catalog, redeems a cashback reward, sees points deducted |
| SC-04 | Customer views analytics page, sees spending breakdown by category chart |
| SC-05 | Customer receives in-app notification after reaching 1,000 points milestone |
| SC-06 | Customer's annual spend crosses $5,000 threshold — tier upgrades to Silver |

### 3.2 Admin Scenarios

| Scenario | Description |
|---|---|
| SC-07 | Admin logs in, views program overview dashboard with aggregate stats |
| SC-08 | Admin views customer list, clicks into a customer profile |
| SC-09 | Admin adds a transaction for a customer |
| SC-10 | Admin updates the Dining category multiplier from 3x to 2.5x |
| SC-11 | Admin adds a new travel reward to the catalog |
| SC-12 | Admin views simulated email notification log |

---

## 4. Business Rules

| ID | Rule |
|---|---|
| BR-01 | Points are always non-negative; redemption SHALL be rejected if insufficient points |
| BR-02 | Tier is recalculated on every transaction add based on current calendar year spend |
| BR-03 | Catalog items with zero availability or deactivated status SHALL NOT be redeemable |
| BR-04 | A customer cannot redeem more points than their current balance |
| BR-05 | Annual spend resets to $0 on January 1st each year (tier recalculated accordingly) |
| BR-06 | Points earned are permanent and do not expire (only reduced by redemptions) |

---

## 5. Out of Scope (Initial Release)

- Real payment processing or card integration
- Actual email delivery
- Partner/merchant portal
- Mobile native app
- Multi-currency support
- Points expiry
- Tier-based automatic multiplier enforcement (display only)
- Personalized AI recommendations
