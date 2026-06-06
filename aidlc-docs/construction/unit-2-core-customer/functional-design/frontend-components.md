# Frontend Components — Unit 2: Core Customer
# PremiumCard Financial Services — Loyalty & Rewards Program

## Dashboard (customer/dashboard.html)

**Extends**: base.html

**Sections**:
1. **Hero row** — Points balance (large), tier badge, tier progress bar
2. **Summary row** — Monthly points card, YTD points card, YTD spend card
3. **Recent Transactions** — Table of 5 most recent, "View All" link
4. **Notifications feed** — Last 5 notifications, empty state if none

**data-testid attributes**:
- `data-testid="dashboard-points-balance"` — large points number
- `data-testid="dashboard-tier-badge"` — tier pill
- `data-testid="dashboard-tier-progress-bar"` — Bootstrap progress bar
- `data-testid="dashboard-tier-progress-text"` — "$X remaining to Gold"
- `data-testid="dashboard-monthly-points"`, `"dashboard-ytd-points"`, `"dashboard-ytd-spend"`
- `data-testid="dashboard-recent-transactions"` — table
- `data-testid="dashboard-notifications"` — notification list
- `data-testid="dashboard-view-all-transactions"` — link

---

## Transaction History (customer/transactions.html)

**Extends**: base.html

**Sections**:
1. **Filter bar** — Category dropdown + Date range dropdown + Apply button
2. **Transactions table** — Date, Merchant, Category, Amount, Points Earned
3. **Add Transaction button** — opens add_transaction.html
4. **Pagination** — prev/next page controls
5. **Empty state** — friendly message when no results

**data-testid attributes**:
- `data-testid="transactions-category-filter"` — select
- `data-testid="transactions-date-filter"` — select
- `data-testid="transactions-filter-apply"` — button
- `data-testid="transactions-table"` — table
- `data-testid="transactions-add-button"` — link/button
- `data-testid="transactions-empty-state"` — shown when no results

---

## Add Transaction Form (customer/add_transaction.html)

**Extends**: base.html

**Form fields**:
| Field | Type | data-testid | Validation |
|---|---|---|---|
| Merchant | text | `add-txn-merchant` | Required, max 200 |
| Amount ($) | number | `add-txn-amount` | Required, > 0, max 99999.99 |
| Category | select | `add-txn-category` | Required |
| Date | date | `add-txn-date` | Required, not future |
| Submit | submit | `add-txn-submit` | — |

---

## Tier Benefits Page (customer/tier_benefits.html)

**Extends**: base.html

**Sections**:
1. All 4 tiers displayed as cards — current tier highlighted
2. Benefits list per tier
3. Spend thresholds shown per tier

**data-testid**: `data-testid="tier-card-{tier_name_lower}"` per card
