# Code Summary — Unit 5: Admin Portal

## Files Created
- `app/services/admin_service.py` — program overview KPIs, customer list/profile, catalog CRUD, category multiplier management
- `app/routes/admin.py` — full admin blueprint: dashboard, customers, customer profile, add transaction, catalog management, category config, notification log
- `app/templates/admin/dashboard.html` — KPI cards, tier distribution, top categories
- `app/templates/admin/customers.html` — searchable customer list with pagination
- `app/templates/admin/customer_profile.html` — full profile with transactions, redemptions, add transaction form
- `app/templates/admin/catalog.html` — catalog management with status filter, activate/deactivate
- `app/templates/admin/catalog_form.html` — add/edit catalog item form
- `app/templates/admin/categories.html` — category multiplier view and update
- `app/templates/admin/notifications.html` — simulated email log with search
- `app/routes/api.py` — REST API endpoints for analytics charts
- `app/services/analytics_service.py` — spending by category, points by month, redemption list
- `app/templates/customer/analytics.html` — Chart.js doughnut + bar charts with date range filter
- `tests/test_admin.py` — 12 tests
- `tests/test_analytics.py` — 4 tests

## Stories Implemented
- [x] US-015: View Spending by Category Chart
- [x] US-016: View Points Earning History Chart
- [x] US-017: View Redemption History on Analytics Page
- [x] US-020: View Program Overview Dashboard
- [x] US-021: View Customer List
- [x] US-022: View Customer Profile
- [x] US-023: Add Transaction for a Customer
- [x] US-024: View Rewards Catalog (Admin)
- [x] US-025: Add a Catalog Item
- [x] US-026: Edit a Catalog Item
- [x] US-027: Deactivate a Catalog Item
- [x] US-028: View Category Multipliers
- [x] US-029: Update a Category Multiplier
- [x] US-030: View Simulated Email Notification Log
