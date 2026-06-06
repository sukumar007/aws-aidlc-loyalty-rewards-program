# Unit of Work Dependencies
# PremiumCard Financial Services — Loyalty & Rewards Program

---

## Dependency Matrix

| Unit | Depends On | Reason |
|---|---|---|
| Unit 1: Foundation | None | No dependencies — builds from scratch |
| Unit 2: Core Customer | Unit 1 | Requires User model, AuthService (RBAC), base templates, Category/TierConfig models |
| Unit 3: Rewards | Unit 1, Unit 2 | Requires User model (points balance), NotificationService (redemption notify), base templates |
| Unit 4: Analytics | Unit 1, Unit 2 | Requires Transaction model (spending data), Redemption model, Category model, base templates |
| Unit 5: Admin Portal | Unit 1, Unit 2, Unit 3, Unit 4 | Requires all models, all services, RBAC decorator |

---

## Dependency Graph

```
Unit 1: Foundation
        |
        +-----> Unit 2: Core Customer
        |               |
        |               +-----> Unit 3: Rewards
        |               |
        |               +-----> Unit 4: Analytics
        |               |
        +---------------+-----> Unit 5: Admin Portal
```

---

## Generation Sequence

| Order | Unit | Rationale |
|---|---|---|
| 1st | Unit 1: Foundation | No dependencies — must be built first; all other units import from it |
| 2nd | Unit 2: Core Customer | Depends only on Unit 1; delivers highest-value customer stories (Must Have) |
| 3rd | Unit 3: Rewards | Depends on Units 1+2; builds on points balance established in Unit 2 |
| 4th | Unit 4: Analytics | Depends on Units 1+2; reads transaction/redemption data created in Units 2+3 |
| 5th | Unit 5: Admin Portal | Depends on all units; wraps all services and models in admin views |

---

## Integration Points Between Units

| From Unit | To Unit | Integration Point |
|---|---|---|
| Unit 2 | Unit 1 | Imports AuthService (RBAC), User model, TierConfig model, Category model |
| Unit 2 | Unit 1 | Extends `customer_bp` blueprint registered in Unit 1's `create_app()` |
| Unit 3 | Unit 1 | Imports User model (points_balance read/write), CatalogItem model, Redemption model |
| Unit 3 | Unit 2 | Calls NotificationService.notify_redemption() after successful redemption |
| Unit 4 | Unit 1 | Imports Transaction, Category, Redemption models |
| Unit 4 | Unit 2 | Reads transactions created by TransactionService |
| Unit 5 | Unit 1 | Imports all models, AuthService RBAC decorator |
| Unit 5 | Unit 2 | Calls TransactionService.add_transaction() for admin-on-behalf feature |
| Unit 5 | Unit 3 | Manages CatalogItem (add/edit/toggle) used by RewardsService |
| Unit 5 | Unit 4 | Reads analytics data for admin overview |

---

## Shared Resources (All Units)

| Resource | Owner | Consumers |
|---|---|---|
| `app/extensions.py` (db, login_manager) | Unit 1 | All units |
| `app/models/` (all models) | Unit 1 | All units |
| `app/templates/base.html` | Unit 1 | All units |
| `app/static/css/main.css` | Unit 1 | All units |
| `config.py`, `run.py` | Unit 1 | All units |
| Flask `session` | Unit 1 (AuthService) | All units (read user_id) |

---

## Rollback Strategy

Since all units contribute to a single Flask monolith, rollback is managed at the file level:

| Scenario | Rollback Approach |
|---|---|
| Unit 2 fails | Remove Unit 2 service/route/template files; Unit 1 remains functional |
| Unit 3 fails | Remove Unit 3 additions; Units 1+2 remain functional |
| Unit 4 fails | Remove Unit 4 additions; Units 1+2+3 remain functional |
| Unit 5 fails | Remove Unit 5 additions; All customer features remain functional |

Each unit is additive — earlier units are never modified by later units (only extended).
