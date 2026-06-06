# Unit of Work — Story Map
# PremiumCard Financial Services — Loyalty & Rewards Program

---

## Story-to-Unit Mapping

| Story ID | Story Title | Unit | Priority | Points |
|---|---|---|---|---|
| US-001 | Customer Registration | Unit 1: Foundation | Must Have | 3 |
| US-002 | Customer Login | Unit 1: Foundation | Must Have | 2 |
| US-003 | Customer Logout | Unit 1: Foundation | Must Have | 1 |
| US-004 | Password Reset | Unit 1: Foundation | Should Have | 3 |
| US-018 | Admin Login | Unit 1: Foundation | Must Have | 2 |
| US-019 | Admin Logout | Unit 1: Foundation | Must Have | 1 |
| **Unit 1 Subtotal** | | | **5 Must Have, 1 Should Have** | **12** |
| | | | | |
| US-005 | View Points Balance and Tier | Unit 2: Core Customer | Must Have | 2 |
| US-006 | View Tier Progress | Unit 2: Core Customer | Must Have | 2 |
| US-007 | View Recent Transactions on Dashboard | Unit 2: Core Customer | Must Have | 2 |
| US-008 | View In-App Notifications | Unit 2: Core Customer | Should Have | 3 |
| US-009 | View Full Transaction History | Unit 2: Core Customer | Must Have | 3 |
| US-010 | Filter Transactions by Category and Date | Unit 2: Core Customer | Should Have | 3 |
| US-011 | Add a Simulated Transaction | Unit 2: Core Customer | Should Have | 3 |
| **Unit 2 Subtotal** | | | **4 Must Have, 3 Should Have** | **18** |
| | | | | |
| US-012 | Browse Rewards Catalog | Unit 3: Rewards | Must Have | 2 |
| US-013 | Redeem a Reward | Unit 3: Rewards | Must Have | 5 |
| US-014 | View Redemption History | Unit 3: Rewards | Should Have | 2 |
| **Unit 3 Subtotal** | | | **2 Must Have, 1 Should Have** | **9** |
| | | | | |
| US-015 | View Spending by Category Chart | Unit 4: Analytics | Should Have | 5 |
| US-016 | View Points Earning History Chart | Unit 4: Analytics | Should Have | 5 |
| US-017 | View Redemption History on Analytics Page | Unit 4: Analytics | Could Have | 2 |
| **Unit 4 Subtotal** | | | **2 Should Have, 1 Could Have** | **12** |
| | | | | |
| US-020 | View Program Overview Dashboard | Unit 5: Admin Portal | Must Have | 5 |
| US-021 | View Customer List | Unit 5: Admin Portal | Must Have | 3 |
| US-022 | View Customer Profile | Unit 5: Admin Portal | Must Have | 3 |
| US-023 | Add Transaction for a Customer | Unit 5: Admin Portal | Should Have | 3 |
| US-024 | View Rewards Catalog (Admin) | Unit 5: Admin Portal | Must Have | 2 |
| US-025 | Add a Catalog Item | Unit 5: Admin Portal | Must Have | 3 |
| US-026 | Edit a Catalog Item | Unit 5: Admin Portal | Should Have | 2 |
| US-027 | Deactivate a Catalog Item | Unit 5: Admin Portal | Should Have | 2 |
| US-028 | View Category Multipliers | Unit 5: Admin Portal | Must Have | 1 |
| US-029 | Update a Category Multiplier | Unit 5: Admin Portal | Should Have | 3 |
| US-030 | View Simulated Email Notification Log | Unit 5: Admin Portal | Could Have | 3 |
| **Unit 5 Subtotal** | | | **6 Must Have, 4 Should Have, 1 Could Have** | **30** |

---

## Coverage Summary

| Unit | Stories | Must Have | Should Have | Could Have | Story Points |
|---|---|---|---|---|---|
| Unit 1: Foundation | 6 | 5 | 1 | 0 | 12 |
| Unit 2: Core Customer | 7 | 4 | 3 | 0 | 18 |
| Unit 3: Rewards | 3 | 2 | 1 | 0 | 9 |
| Unit 4: Analytics | 3 | 0 | 2 | 1 | 12 |
| Unit 5: Admin Portal | 11 | 6 | 4 | 1 | 30 |
| **Total** | **30** | **17** | **11** | **2** | **81** |

All 30 stories are assigned. No stories are unassigned.

---

## MoSCoW Coverage by Unit

```
Unit 1: Foundation       [MMMM M S    ]  5 Must, 1 Should
Unit 2: Core Customer    [MMMM SSS    ]  4 Must, 3 Should
Unit 3: Rewards          [MM   S      ]  2 Must, 1 Should
Unit 4: Analytics        [     SS C   ]  2 Should, 1 Could
Unit 5: Admin Portal     [MMMMMM SSSS C]  6 Must, 4 Should, 1 Could
```

---

## Generation Order with Story Coverage

| Step | Unit | Stories Delivered | Runnable State |
|---|---|---|---|
| 1 | Unit 1: Foundation | US-001, 002, 003, 004, 018, 019 | App runs; auth works; DB seeded |
| 2 | Unit 2: Core Customer | US-005, 006, 007, 008, 009, 010, 011 | Customer dashboard, transactions, tier, notifications |
| 3 | Unit 3: Rewards | US-012, 013, 014 | Catalog browsing and redemption |
| 4 | Unit 4: Analytics | US-015, 016, 017 | Spending charts and analytics |
| 5 | Unit 5: Admin Portal | US-020 through US-030 | Full admin portal |
