# Functional Design — Unit 3: Rewards

## Domain Entities

### CatalogItem (active use)
All fields defined in Unit 1. Unit 3 owns catalog browsing and redemption logic.

| Field | Notes |
|---|---|
| is_active | Only active items shown to customers; admin can toggle |
| points_cost | Must be > 0; deducted from user.points_balance on redemption |
| category | 'Cashback' or 'Travel' — used for catalog filtering |

### Redemption (active use)
Created on successful redemption. Immutable after creation.

### User (extended)
- `points_balance` decremented by `catalog_item.points_cost` on redemption
- Balance must never go below 0

---

## Business Rules

### BR-REWARDS-01: Redemption Eligibility
- Item must be active (`is_active == True`)
- User must have `points_balance >= catalog_item.points_cost`
- Both checks must pass atomically before deducting points

### BR-REWARDS-02: Points Deduction
- `user.points_balance -= catalog_item.points_cost`
- Deduction and Redemption record creation in single `db.session.commit()`
- If item deactivated between page load and submit: return error, no deduction

### BR-REWARDS-03: Catalog Display
- Only `is_active == True` items shown to customers
- Items with `points_cost > user.points_balance` shown with visual "insufficient points" indicator
- Admin sees all items including inactive

### BR-REWARDS-04: Redemption History
- Ordered by `redeemed_at DESC`
- Shows item name, points spent, date

---

## Business Logic Flows

### Browse Catalog
```
Input: category=None|'Cashback'|'Travel'

1. Query CatalogItem WHERE is_active == True
2. If category: add filter category == category
3. Order by category ASC, points_cost ASC
4. Return list
```

### Redeem Item
```
Input: user_id, item_id

1. Fetch CatalogItem by item_id
   → if not found: return (None, 'Item not found.')
2. Check item.is_active
   → if False: return (None, 'This item is no longer available.')
3. Fetch User by user_id
4. Check user.points_balance >= item.points_cost
   → if False: return (None, f'Insufficient points. You need {item.points_cost - user.points_balance:,} more points.')
5. user.points_balance -= item.points_cost
6. Create Redemption(user_id, catalog_item_id=item_id, points_spent=item.points_cost)
7. db.session.commit()
8. NotificationService.notify_redemption(user_id, item.name, item.points_cost)
9. Return (redemption, None)
```

---

## Frontend Components

### catalog.html
- Category filter tabs: All / Cashback / Travel
- Grid of catalog item cards (Bootstrap col-md-4)
- Each card: name, description, category badge, points cost
- Affordability: green "Redeem" button if affordable; grey disabled button + "Need X more points" if not
- `data-testid="catalog-item-{item.id}"`, `data-testid="catalog-redeem-{item.id}"`

### redemptions.html
- Table: Item Name, Category, Points Spent, Date
- Empty state if no redemptions
- `data-testid="redemptions-table"`
