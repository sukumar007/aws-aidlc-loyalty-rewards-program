# Integration Test Instructions
# PremiumCard Financial Services — Loyalty & Rewards Program

## Purpose

Integration tests verify that the units work correctly together end-to-end — from HTTP request through service layer to database and back. These tests use the Flask test client against an in-memory SQLite database.

---

## Setup

No additional services required. Uses the same pytest setup as unit tests.

```bash
# Ensure venv is activated and dependencies installed
pytest tests/test_integration.py -v
```

---

## Integration Test Scenarios

### Scenario 1: Full Customer Registration → Earn → Redeem Flow

**Tests**: Unit 1 → Unit 2 → Unit 3 interaction

**Steps**:
1. Register new customer via POST `/register`
2. Verify welcome notification created (Unit 1 → Unit 2 integration)
3. Add transaction via POST `/transactions/add`
4. Verify points balance updated and tier recalculated (Unit 2 internal)
5. Verify milestone notification created if threshold crossed (Unit 2 → Notification)
6. Browse catalog via GET `/catalog`
7. Redeem item via POST `/catalog/redeem/<id>`
8. Verify points deducted and redemption notification created (Unit 3 → Notification)
9. Verify redemption appears in history

**Expected**: All steps complete without error; points balance reflects earn and deduct correctly.

---

### Scenario 2: Tier Progression Flow

**Tests**: TransactionService → TierService → NotificationService

**Steps**:
1. Register customer (Bronze tier, $0 spend)
2. Add transactions totalling $5,000+ in current year
3. Verify tier upgrades to Silver
4. Verify tier_upgrade notification created
5. Add transactions totalling $15,000+ total
6. Verify tier upgrades to Gold

**Expected**: Tier recalculates correctly at each threshold; notifications generated once per upgrade.

---

### Scenario 3: Admin Manages Catalog → Customer Redeems

**Tests**: Unit 5 (Admin) → Unit 3 (Rewards) interaction

**Steps**:
1. Login as admin
2. Add new catalog item via POST `/admin/catalog/add`
3. Verify item appears in customer-facing catalog
4. Login as customer
5. Redeem the new item
6. Login as admin
7. Verify redemption appears in customer profile

**Expected**: Admin-created items immediately available to customers; redemptions visible in admin view.

---

### Scenario 4: Analytics Reflects Transaction Data

**Tests**: Unit 2 (Transactions) → Unit 4 (Analytics) interaction

**Steps**:
1. Register customer
2. Add 5 transactions across 3 different categories
3. GET `/api/analytics/spending?date_range=all`
4. Verify response contains correct category totals
5. GET `/api/analytics/points?date_range=all`
6. Verify response contains correct monthly points

**Expected**: Analytics API returns accurate aggregations matching transaction data.

---

### Scenario 5: RBAC Enforcement

**Tests**: AuthService → All protected routes

**Steps**:
1. Access `/dashboard` without login → expect redirect to `/login`
2. Access `/admin/dashboard` as customer → expect 403
3. Access `/dashboard` as admin → expect 403
4. Access `/admin/dashboard` as admin → expect 200

**Expected**: All role boundaries enforced correctly.

---

## Running Integration Tests

Create `tests/test_integration.py` and run:

```bash
pytest tests/test_integration.py -v
```

Or run all tests together:

```bash
pytest tests/ -v
```

---

## Manual Integration Verification

For a quick manual smoke test after starting the app:

1. Open `http://localhost:5000` → should redirect to `/login`
2. Login as `emma.johnson@example.com` / `Customer1!` → should see dashboard with points and Platinum tier
3. Navigate to Transactions → should see 10-20 pre-seeded transactions
4. Navigate to Rewards → should see 11 catalog items
5. Navigate to Analytics → should see spending chart populated
6. Logout → login as `admin@premiumcard.com` / `Admin1234!`
7. Navigate to `/admin/dashboard` → should see program KPIs
8. Navigate to Customers → should see 5 sample customers
9. Navigate to Catalog → should see all 11 items
10. Navigate to Categories → should see 7 categories with multipliers
