# Domain Entities — Unit 1: Foundation
# PremiumCard Financial Services — Loyalty & Rewards Program

---

## Entity: User

**Purpose**: Represents both customer cardholders and admin staff. Central entity of the system.

| Field | Type | Constraints | Description |
|---|---|---|---|
| id | Integer | PK, auto-increment | Unique identifier |
| email | String(255) | UNIQUE, NOT NULL, indexed | Login credential and identifier |
| password_hash | String(255) | NOT NULL | Bcrypt hash — never store plaintext |
| first_name | String(100) | NOT NULL | Customer first name |
| last_name | String(100) | NOT NULL | Customer last name |
| role | Enum('customer','admin') | NOT NULL, default='customer' | Determines access level |
| points_balance | Integer | NOT NULL, default=0, >= 0 | Current accumulated points |
| current_tier | String(20) | NOT NULL, default='Bronze' | Bronze / Silver / Gold / Platinum |
| created_at | DateTime | NOT NULL, default=utcnow | Account creation timestamp |
| reset_token | String(100) | NULLABLE | Active password reset token |
| reset_token_expiry | DateTime | NULLABLE | Token expiry (1 hour from generation) |

**Invariants**:
- points_balance must never go below 0
- email must be unique across all users
- role is immutable after creation (no role escalation)
- password_hash must never be None after registration

---

## Entity: Category

**Purpose**: Defines spending categories and their point multipliers. Seeded at startup, configurable by admin.

| Field | Type | Constraints | Description |
|---|---|---|---|
| id | Integer | PK, auto-increment | Unique identifier |
| name | String(50) | UNIQUE, NOT NULL | Category display name |
| multiplier | Float | NOT NULL, default=1.0, 1.0–5.0 | Points multiplier applied to transaction amount |

**Seed values**:

| Name | Multiplier |
|---|---|
| Dining | 3.0 |
| Travel | 3.0 |
| Groceries | 2.0 |
| Gas | 2.0 |
| Shopping | 1.5 |
| Entertainment | 2.0 |
| Healthcare | 1.0 |

---

## Entity: TierConfig

**Purpose**: Defines tier thresholds and benefits. Seeded at startup, read-only at runtime.

| Field | Type | Constraints | Description |
|---|---|---|---|
| id | Integer | PK, auto-increment | Unique identifier |
| name | String(20) | UNIQUE, NOT NULL | Bronze / Silver / Gold / Platinum |
| min_spend | Float | NOT NULL, >= 0 | Minimum annual spend to qualify |
| max_spend | Float | NULLABLE | Maximum annual spend (NULL = no upper limit) |
| sort_order | Integer | NOT NULL | Display and comparison order (1=Bronze, 4=Platinum) |
| benefits_json | Text | NOT NULL | JSON array of benefit strings |

**Seed values**:

| Name | Min Spend | Max Spend | Sort Order |
|---|---|---|---|
| Bronze | 0 | 4999.99 | 1 |
| Silver | 5000 | 14999.99 | 2 |
| Gold | 15000 | 29999.99 | 3 |
| Platinum | 30000 | NULL | 4 |

---

## Entity: CatalogItem (schema only — populated in Unit 3)

| Field | Type | Constraints | Description |
|---|---|---|---|
| id | Integer | PK, auto-increment | Unique identifier |
| name | String(200) | NOT NULL | Reward item name |
| description | Text | NOT NULL | Detailed description |
| category | String(50) | NOT NULL | 'Cashback' or 'Travel' |
| points_cost | Integer | NOT NULL, > 0 | Points required to redeem |
| is_active | Boolean | NOT NULL, default=True | Whether item is available for redemption |

---

## Entity: Transaction (schema only — populated in Unit 2)

| Field | Type | Constraints | Description |
|---|---|---|---|
| id | Integer | PK, auto-increment | Unique identifier |
| user_id | Integer | FK → User.id, NOT NULL | Owning customer |
| merchant | String(200) | NOT NULL | Merchant name |
| amount | Float | NOT NULL, > 0 | Transaction amount in USD |
| category_id | Integer | FK → Category.id, NOT NULL | Spending category |
| points_earned | Integer | NOT NULL, >= 0 | Points awarded for this transaction |
| date | Date | NOT NULL | Transaction date |
| created_at | DateTime | NOT NULL, default=utcnow | Record creation timestamp |

---

## Entity: Redemption (schema only — populated in Unit 3)

| Field | Type | Constraints | Description |
|---|---|---|---|
| id | Integer | PK, auto-increment | Unique identifier |
| user_id | Integer | FK → User.id, NOT NULL | Redeeming customer |
| catalog_item_id | Integer | FK → CatalogItem.id, NOT NULL | Redeemed item |
| points_spent | Integer | NOT NULL, > 0 | Points deducted |
| redeemed_at | DateTime | NOT NULL, default=utcnow | Redemption timestamp |

---

## Entity: Notification (schema only — populated in Unit 2)

| Field | Type | Constraints | Description |
|---|---|---|---|
| id | Integer | PK, auto-increment | Unique identifier |
| user_id | Integer | FK → User.id, NOT NULL | Recipient customer |
| type | String(50) | NOT NULL | 'welcome', 'tier_upgrade', 'milestone', 'redemption' |
| message | Text | NOT NULL | In-app notification text |
| email_subject | String(200) | NOT NULL | Simulated email subject |
| email_body | Text | NOT NULL | Simulated email body |
| created_at | DateTime | NOT NULL, default=utcnow | Notification timestamp |
