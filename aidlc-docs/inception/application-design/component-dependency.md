# Component Dependencies
# PremiumCard Financial Services — Loyalty & Rewards Program

---

## Dependency Matrix

| Component | Depends On | Direction |
|---|---|---|
| AuthService | NotificationService, User model | AuthService → NotificationService |
| TransactionService | TierService, NotificationService, Transaction/Category/User models | TransactionService → TierService, NotificationService |
| TierService | TransactionService (spend only), NotificationService, TierConfig/User models | TierService → NotificationService; TierService → TransactionService (read-only) |
| RewardsService | NotificationService, CatalogItem/Redemption/User models | RewardsService → NotificationService |
| NotificationService | Notification model only | No upstream service dependencies |
| AnalyticsService | Transaction/Category/Redemption models only | No upstream service dependencies |
| AdminService | TransactionService, all models | AdminService → TransactionService |
| SeedService | All services and models | SeedService → all (startup only) |

---

## Dependency Graph

```
                    +-------------------+
                    | NotificationService|  (no upstream deps)
                    +-------------------+
                      ^       ^       ^
                      |       |       |
              +-------+   +---+   +---+-------+
              |           |               |
       AuthService  TransactionService  RewardsService
              |           |
              |     +------+
              |     |
              |  TierService
              |     |
              |     +---> NotificationService (tier upgrade)
              |     +---> TransactionService (get_annual_spend only)
              |
       AdminService ---> TransactionService (add on behalf)
              |
       SeedService ---> all (startup init only)

       AnalyticsService  (no upstream service deps — models only)
```

---

## Communication Patterns

### Synchronous In-Process Calls
All service-to-service communication is synchronous Python method calls within the same Flask process. No message queues, no HTTP calls between services.

### Database Access Pattern
- All database access goes through SQLAlchemy ORM
- Services use `db.session` for all reads and writes
- Transactions are committed at the service layer (not in route handlers)
- Route handlers never access `db.session` directly

### Session State
- Flask `session` (server-side) is managed exclusively by AuthService
- Other services receive `user_id` as a parameter — they do not read from session directly

---

## Circular Dependency Resolution

**TierService ↔ TransactionService**:
- TransactionService calls `TierService.recalculate_user_tier()` after adding a transaction
- TierService calls `TransactionService.get_annual_spend()` to compute spend
- Resolution: `get_annual_spend()` is a pure read method that queries the Transaction model directly — it does not call back into TransactionService's write path, avoiding a true circular dependency

**Implementation approach**: Use lazy imports or pass `db` session directly to `get_annual_spend` to break the import cycle if needed at implementation time.

---

## Data Flow Diagrams

### Customer Registration Flow
```
Browser → POST /register
  → AuthService.register_user()
    → User model (create)
    → NotificationService.notify_welcome()
      → Notification model (create)
  → session set
  → redirect /dashboard
```

### Add Transaction Flow
```
Browser → POST /transactions/add
  → TransactionService.add_transaction()
    → Category model (read multiplier)
    → Transaction model (create)
    → User model (update points_balance)
    → TierService.recalculate_user_tier()
      → TransactionService.get_annual_spend() (read-only)
      → TierConfig model (read)
      → User model (update tier if changed)
      → NotificationService.notify_tier_upgrade() (if tier changed)
    → NotificationService.notify_milestone() (if milestone crossed)
  → redirect /transactions
```

### Redemption Flow
```
Browser → POST /catalog/redeem/<item_id>
  → RewardsService.redeem_item()
    → CatalogItem model (read, validate active)
    → User model (read points_balance, validate sufficient)
    → User model (update points_balance - points_cost)
    → Redemption model (create)
    → NotificationService.notify_redemption()
      → Notification model (create)
  → redirect /catalog
```

---

## Flask Application Structure

```
my-project/
+-- app/
|   +-- __init__.py          (application factory: create_app())
|   +-- models/
|   |   +-- __init__.py
|   |   +-- user.py
|   |   +-- transaction.py
|   |   +-- category.py
|   |   +-- catalog_item.py
|   |   +-- redemption.py
|   |   +-- notification.py
|   |   +-- tier_config.py
|   +-- services/
|   |   +-- __init__.py
|   |   +-- auth_service.py
|   |   +-- transaction_service.py
|   |   +-- tier_service.py
|   |   +-- rewards_service.py
|   |   +-- notification_service.py
|   |   +-- analytics_service.py
|   |   +-- admin_service.py
|   |   +-- seed_service.py
|   +-- routes/
|   |   +-- __init__.py
|   |   +-- auth.py           (auth_bp)
|   |   +-- customer.py       (customer_bp)
|   |   +-- admin.py          (admin_bp)
|   |   +-- api.py            (api_bp)
|   +-- templates/
|   |   +-- base.html
|   |   +-- auth/
|   |   +-- customer/
|   |   +-- admin/
|   +-- static/
|       +-- css/
|       +-- js/
+-- instance/
|   +-- premiumcard.db        (SQLite database file)
+-- config.py
+-- run.py
+-- requirements.txt
```
