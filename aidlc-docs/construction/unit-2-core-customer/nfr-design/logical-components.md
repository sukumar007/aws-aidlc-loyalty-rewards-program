# Logical Components — Unit 2: Core Customer

| Component | File | Responsibility |
|---|---|---|
| TransactionService | app/services/transaction_service.py | add_transaction, get_transactions, calculate_points, get_annual_spend, get_transaction_summary, get_recent_transactions |
| TierService | app/services/tier_service.py | recalculate_user_tier, get_tier_progress, get_tier_for_spend, get_tier_config, get_all_tiers |
| NotificationService | app/services/notification_service.py | notify_tier_upgrade, notify_milestone, get_notifications |
| Customer Routes (extended) | app/routes/customer.py | /dashboard, /transactions, /transactions/add, /tier-benefits |
| Dashboard Template | app/templates/customer/dashboard.html | Points, tier, progress, recent txns, notifications |
| Transactions Template | app/templates/customer/transactions.html | Full history with filters |
| Add Transaction Template | app/templates/customer/add_transaction.html | Add transaction form |
| Tier Benefits Template | app/templates/customer/tier_benefits.html | All tier cards |
