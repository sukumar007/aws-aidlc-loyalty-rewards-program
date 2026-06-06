# Business Logic Model — Unit 2: Core Customer
# PremiumCard Financial Services — Loyalty & Rewards Program

## 1. Add Transaction Flow

```
Input: user_id, merchant, amount, category_id, date

1. Validate amount > 0 and <= 99999.99     → error if invalid
2. Validate date not in future             → error if invalid
3. Fetch Category by category_id           → error if not found
4. points_earned = floor(amount * category.multiplier)
5. Create Transaction(user_id, merchant, amount, category_id, points_earned, date)
6. user.points_balance += points_earned
7. db.session.add(transaction); db.session.commit()
8. Call TierService.recalculate_user_tier(user_id)
9. Check milestone: for each threshold in [1000,5000,10000,25000,50000]:
     if user.points_balance >= threshold AND no existing milestone notification for threshold:
       NotificationService.notify_milestone(user_id, threshold)
10. Return transaction
```

## 2. Get Transactions Flow (with filters)

```
Input: user_id, category_id=None, date_range='all', page=1, per_page=20

1. Base query: Transaction.user_id == user_id
2. If category_id: add filter category_id == category_id
3. If date_range == 'last_30':  add filter date >= today - 30 days
   If date_range == 'last_90':  add filter date >= today - 90 days
   If date_range == 'last_12m': add filter date >= today - 365 days
4. Order by date DESC, created_at DESC
5. Paginate(page, per_page)
6. Return pagination object
```

## 3. Tier Recalculation Flow

```
Input: user_id

1. annual_spend = SUM(Transaction.amount) WHERE user_id=user_id
                  AND YEAR(date) == current_year
2. Find TierConfig where min_spend <= annual_spend
                         AND (max_spend IS NULL OR annual_spend <= max_spend)
3. old_tier = user.current_tier
4. new_tier = tier_config.name
5. If new_tier != old_tier AND sort_order(new_tier) > sort_order(old_tier):
     user.current_tier = new_tier
     db.session.commit()
     NotificationService.notify_tier_upgrade(user_id, old_tier, new_tier)
6. Else if new_tier != old_tier (downgrade — silent update):
     user.current_tier = new_tier
     db.session.commit()
7. Return tier_config
```

## 4. Tier Progress Flow

```
Input: user_id

1. annual_spend = get_annual_spend(user_id, current_year)
2. current_tier_config = get_tier_for_spend(annual_spend)
3. If current_tier == 'Platinum':
     return {current_tier:'Platinum', progress_pct:100,
             next_tier:None, spend_remaining:0, ...}
4. next_tier_config = TierConfig WHERE sort_order == current_tier_config.sort_order + 1
5. spend_remaining = next_tier_config.min_spend - annual_spend
6. tier_range = next_tier_config.min_spend - current_tier_config.min_spend
7. progress_pct = min(100, int((annual_spend - current_tier_config.min_spend)
                               / tier_range * 100))
8. Return TierProgress value object
```

## 5. Transaction Summary Flow

```
Input: user_id

1. today = date.today()
2. month_start = date(today.year, today.month, 1)
3. year_start  = date(today.year, 1, 1)
4. monthly_points = SUM(points_earned) WHERE user_id=user_id AND date >= month_start
5. ytd_points     = SUM(points_earned) WHERE user_id=user_id AND date >= year_start
6. monthly_spend  = SUM(amount)        WHERE user_id=user_id AND date >= month_start
7. ytd_spend      = SUM(amount)        WHERE user_id=user_id AND date >= year_start
8. Return TransactionSummary value object
```

## 6. Notification Generation Flows

```
notify_tier_upgrade(user_id, old_tier, new_tier):
  message = f"Congratulations! You've been upgraded to {new_tier} tier."
  email_subject = f"You've reached {new_tier} status!"
  email_body = f"Dear {user.first_name}, your annual spend has qualified you for {new_tier} tier..."
  Create Notification(user_id, type='tier_upgrade', message, email_subject, email_body)

notify_milestone(user_id, milestone_points):
  message = f"You've earned {milestone_points:,} points! Keep spending to unlock more rewards."
  email_subject = f"Milestone reached: {milestone_points:,} points!"
  Create Notification(user_id, type='milestone', ...)
```
