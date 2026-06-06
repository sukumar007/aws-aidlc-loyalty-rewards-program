# Domain Entities — Unit 2: Core Customer
# PremiumCard Financial Services — Loyalty & Rewards Program

## Entities Used (defined in Unit 1, extended here)

### Transaction (active use)
All fields defined in Unit 1. Unit 2 owns the creation and retrieval logic.

**Key computed values**:
- `points_earned = floor(amount * category.multiplier)`
- Annual spend = SUM(amount) WHERE user_id = X AND YEAR(date) = current_year

### User (extended)
- `points_balance` — updated on every new transaction
- `current_tier` — recalculated after every transaction

### TierConfig (read)
Tier thresholds used for progression calculation:

| Tier | Min Spend | Max Spend | Sort Order |
|---|---|---|---|
| Bronze | $0 | $4,999.99 | 1 |
| Silver | $5,000 | $14,999.99 | 2 |
| Gold | $15,000 | $29,999.99 | 3 |
| Platinum | $30,000 | — | 4 |

### Notification (active use)
Unit 2 owns notification creation for: welcome (Unit 1 calls this), tier_upgrade, milestone.

**Milestone thresholds**: 1,000 / 5,000 / 10,000 / 25,000 / 50,000 points

### Category (read)
Used to look up multiplier when calculating points per transaction.

## Value Objects

### TierProgress
```
{
  current_tier: str,
  current_spend: float,
  next_tier: str | None,
  next_threshold: float | None,
  spend_remaining: float,
  progress_pct: int   # 0-100
}
```

### TransactionSummary
```
{
  monthly_points: int,   # points earned in current calendar month
  ytd_points: int,       # points earned in current calendar year
  monthly_spend: float,
  ytd_spend: float
}
```
