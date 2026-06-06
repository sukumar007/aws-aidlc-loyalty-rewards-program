# Code Generation Plan — Unit 2: Core Customer

## Unit Context
- **Stories**: US-005, US-006, US-007, US-008, US-009, US-010, US-011
- **Dependencies**: Unit 1 (models, AuthService, base templates)

## Generation Steps
- [x] Step 1: app/services/notification_service.py
- [x] Step 2: app/services/tier_service.py
- [x] Step 3: app/services/transaction_service.py
- [x] Step 4: app/routes/customer.py (full — replaces stub)
- [x] Step 5: app/templates/customer/dashboard.html
- [x] Step 6: app/templates/customer/transactions.html
- [x] Step 7: app/templates/customer/add_transaction.html
- [x] Step 8: app/templates/customer/tier_benefits.html
- [x] Step 9: tests/test_transactions.py
- [x] Step 10: tests/test_tier.py
- [x] Step 11: tests/test_notifications.py
- [x] Step 12: aidlc-docs/construction/unit-2-core-customer/code/code-summary.md

## Story Traceability
| Story | Steps |
|---|---|
| US-005: View Points Balance and Tier | Steps 2, 4, 5 |
| US-006: View Tier Progress | Steps 2, 4, 5 |
| US-007: View Recent Transactions on Dashboard | Steps 3, 4, 5 |
| US-008: View In-App Notifications | Steps 1, 4, 5 |
| US-009: View Full Transaction History | Steps 3, 4, 6 |
| US-010: Filter Transactions | Steps 3, 4, 6 |
| US-011: Add Simulated Transaction | Steps 3, 4, 7 |
