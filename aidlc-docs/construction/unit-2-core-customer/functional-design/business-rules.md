# Business Rules — Unit 2: Core Customer
# PremiumCard Financial Services — Loyalty & Rewards Program

## Transaction Rules

### BR-TXN-01: Points Calculation
- `points_earned = floor(transaction.amount * category.multiplier)`
- Minimum points per transaction: 0 (never negative)
- Points are always whole integers (floor, not round)

### BR-TXN-02: Transaction Amount Validation
- Amount must be > 0
- Amount must be a valid positive number (no negative, no zero)
- Maximum amount per transaction: $99,999.99

### BR-TXN-03: Points Balance Update
- After every new transaction: `user.points_balance += transaction.points_earned`
- Points balance must never go below 0

### BR-TXN-04: Annual Spend Scope
- Annual spend = SUM of transaction amounts WHERE date falls in current calendar year (Jan 1 – Dec 31)
- Transactions from prior years do not count toward current tier

### BR-TXN-05: Transaction Date
- Transaction date must not be in the future
- Transaction date must be within the current calendar year for tier calculation purposes
- Historical dates (prior years) are allowed for record-keeping but excluded from tier calc

## Tier Rules

### BR-TIER-01: Tier Determination
- Tier is determined solely by current calendar year annual spend
- Tier is recalculated after every new transaction
- Tier assignment: find TierConfig where `min_spend <= annual_spend` and (`max_spend IS NULL OR annual_spend <= max_spend`)

### BR-TIER-02: Tier Upgrade Notification
- When recalculation results in a higher tier than current: generate tier_upgrade notification
- Tier order: Bronze(1) < Silver(2) < Gold(3) < Platinum(4)
- Tier downgrades do not generate notifications (tier only upgrades within a year)

### BR-TIER-03: Platinum Cap
- Platinum tier has no upper spend limit (max_spend IS NULL)
- Progress bar shows "Maximum Tier Achieved" when user is Platinum

## Notification Rules

### BR-NOTIF-01: Milestone Thresholds
- Milestones: 1,000 / 5,000 / 10,000 / 25,000 / 50,000 cumulative points
- A milestone notification is generated only once per threshold (check if notification already exists for that milestone)
- Check after every transaction: if new points_balance crosses a threshold not yet notified

### BR-NOTIF-02: Notification Types
- `welcome` — on registration (Unit 1)
- `tier_upgrade` — when tier increases
- `milestone` — when points cross a threshold
- `redemption` — on successful redemption (Unit 3)

### BR-NOTIF-03: Notification Display
- Dashboard shows 5 most recent notifications (newest first)
- Notifications are never deleted — append-only log
