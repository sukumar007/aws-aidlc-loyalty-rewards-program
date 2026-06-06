# Business Rules — Unit 1: Foundation
# PremiumCard Financial Services — Loyalty & Rewards Program

---

## Authentication Rules

### BR-AUTH-01: Email Uniqueness
- Email addresses must be unique across all users (customers and admins)
- Registration must fail with a clear error if email already exists
- Comparison is case-insensitive (normalize to lowercase before storing and comparing)

### BR-AUTH-02: Password Requirements
- Minimum 8 characters
- Must be hashed using bcrypt before storage
- Plaintext password must never be persisted or logged

### BR-AUTH-03: Login Validation
- Login must verify email (case-insensitive) and bcrypt password hash
- Failed login returns a generic error — must not reveal whether email or password was wrong
- Maximum 5 failed login attempts before account is temporarily locked for 15 minutes

### BR-AUTH-04: Session Management
- Session is created on successful login containing: user_id, role, first_name
- Session expires after 30 minutes of inactivity
- Session is fully invalidated on logout (all session keys cleared)
- Accessing any protected route without a valid session redirects to /login

### BR-AUTH-05: Role-Based Access Control
- Routes decorated with `@require_role('customer')` are inaccessible to admins and unauthenticated users
- Routes decorated with `@require_role('admin')` are inaccessible to customers and unauthenticated users
- Unauthorized access returns 403 or redirects to login with a flash message

### BR-AUTH-06: Password Reset
- Reset token is a 32-byte URL-safe random string (secrets.token_urlsafe(32))
- Token expires 1 hour after generation
- Token is single-use — invalidated immediately after successful password reset
- If email not found, show generic confirmation message (no account enumeration)
- New password must meet BR-AUTH-02 requirements

---

## Seed Data Rules

### BR-SEED-01: Idempotent Seeding
- Seed data is only inserted if the database is empty (no existing User records)
- Running the application multiple times must not duplicate seed data

### BR-SEED-02: Admin Account
- One admin account seeded with: email=`admin@premiumcard.com`, password=`Admin1234!`, role=`admin`

### BR-SEED-03: Sample Customers
- 5 sample customers seeded spanning all 4 tiers:
  - Customer 1: Bronze tier (low annual spend)
  - Customer 2: Silver tier
  - Customer 3: Gold tier
  - Customer 4: Platinum tier
  - Customer 5: Bronze tier (newly registered, minimal transactions)
- Each customer (except Customer 5) has 10–20 transactions across multiple categories
- Transactions are dated within the current calendar year to ensure correct tier calculation

### BR-SEED-04: Tier Recalculation After Seeding
- After seeding transactions, TierService.recalculate_user_tier() must be called for each seeded customer
- This ensures points_balance and current_tier are accurate from first run

---

## Data Integrity Rules

### BR-DATA-01: Points Balance Non-Negative
- points_balance must never be set below 0 under any operation
- Any operation that would result in a negative balance must be rejected

### BR-DATA-02: Referential Integrity
- Deleting a User is not supported (soft-delete only if needed in future)
- All foreign key relationships must be enforced at the database level

### BR-DATA-03: Tier Config Immutability
- TierConfig records are read-only at runtime — only modified via seed or direct DB admin
- Tier thresholds: Bronze $0–$4,999.99, Silver $5,000–$14,999.99, Gold $15,000–$29,999.99, Platinum $30,000+
