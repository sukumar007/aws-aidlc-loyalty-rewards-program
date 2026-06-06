# Component Methods
# PremiumCard Financial Services — Loyalty & Rewards Program

**Note**: Detailed business rule implementations are defined in Functional Design (CONSTRUCTION phase). This document captures method signatures, inputs, outputs, and high-level purpose.

---

## AuthService

| Method | Inputs | Output | Purpose |
|---|---|---|---|
| `register_user(email, password, first_name, last_name)` | str, str, str, str | `(User, None)` or `(None, error_msg)` | Create new customer account with hashed password |
| `authenticate_user(email, password)` | str, str | `User` or `None` | Verify credentials and return user if valid |
| `logout_user()` | — | None | Clear session data |
| `generate_reset_token(email)` | str | `str` or `None` | Generate time-limited reset token for email |
| `validate_reset_token(token)` | str | `User` or `None` | Validate token and return associated user |
| `reset_password(user, new_password)` | User, str | bool | Update user password hash |
| `get_current_user()` | — | `User` or `None` | Return currently authenticated user from session |
| `require_role(role)` | str | decorator | Route decorator enforcing role-based access |

---

## TransactionService

| Method | Inputs | Output | Purpose |
|---|---|---|---|
| `add_transaction(user_id, merchant, amount, category_id, date)` | int, str, float, int, date | `Transaction` | Create transaction, calculate points, update tier |
| `get_transactions(user_id, category_id, date_range, page, per_page)` | int, int?, str?, int, int | `Pagination` | Return filtered, paginated transaction list |
| `calculate_points(amount, category_id)` | float, int | int | Apply category multiplier and return points earned |
| `get_annual_spend(user_id, year)` | int, int | float | Sum transaction amounts for given user and year |
| `get_transaction_summary(user_id)` | int | dict | Return monthly and YTD points totals |

---

## TierService

| Method | Inputs | Output | Purpose |
|---|---|---|---|
| `get_tier_for_spend(annual_spend)` | float | `TierConfig` | Return tier matching the given annual spend amount |
| `recalculate_user_tier(user_id)` | int | `TierConfig` | Recalculate and persist user's current tier |
| `get_tier_progress(user_id)` | int | dict | Return current spend, next threshold, progress percentage |
| `get_all_tiers()` | — | list[TierConfig] | Return all tier configurations |
| `get_tier_benefits(tier_name)` | str | list[str] | Return benefit list for a given tier |

---

## RewardsService

| Method | Inputs | Output | Purpose |
|---|---|---|---|
| `get_catalog_items(category, include_inactive)` | str?, bool | list[CatalogItem] | Return catalog items with optional category filter |
| `get_catalog_item(item_id)` | int | `CatalogItem` or `None` | Return single catalog item by ID |
| `redeem_item(user_id, item_id)` | int, int | `(Redemption, None)` or `(None, error_msg)` | Process redemption, deduct points, generate notification |
| `get_redemption_history(user_id)` | int | list[Redemption] | Return all redemptions for a user |
| `get_user_points_balance(user_id)` | int | int | Return current points balance |

---

## NotificationService

| Method | Inputs | Output | Purpose |
|---|---|---|---|
| `create_notification(user_id, type, message, email_subject, email_body)` | int, str, str, str, str | `Notification` | Persist in-app notification and simulated email entry |
| `get_notifications(user_id, limit)` | int, int? | list[Notification] | Return recent notifications for a user |
| `notify_tier_upgrade(user_id, old_tier, new_tier)` | int, str, str | None | Generate tier upgrade notification |
| `notify_milestone(user_id, milestone_points)` | int, int | None | Generate points milestone notification |
| `notify_redemption(user_id, item_name, points_spent)` | int, str, int | None | Generate redemption confirmation notification |
| `notify_welcome(user_id)` | int | None | Generate welcome notification on registration |
| `get_all_notifications_log()` | — | list[Notification] | Return all notifications for admin email log |

---

## AnalyticsService

| Method | Inputs | Output | Purpose |
|---|---|---|---|
| `get_spending_by_category(user_id, date_range)` | int, str | list[dict] | Return spend totals per category for chart |
| `get_points_by_month(user_id, date_range)` | int, str | list[dict] | Return points earned per month for trend chart |
| `get_redemption_list(user_id)` | int | list[dict] | Return redemption history for analytics page |

---

## AdminService

| Method | Inputs | Output | Purpose |
|---|---|---|---|
| `get_program_overview()` | — | dict | Return aggregate KPIs: total customers, points issued, redemptions, tier distribution, top categories |
| `get_all_customers(search, page, per_page)` | str?, int, int | `Pagination` | Return paginated, searchable customer list |
| `get_customer_profile(user_id)` | int | dict | Return full customer profile with transactions, redemptions, notifications |
| `add_catalog_item(name, description, category, points_cost)` | str, str, str, int | `CatalogItem` | Create new catalog item |
| `update_catalog_item(item_id, **fields)` | int, kwargs | `CatalogItem` | Update catalog item fields |
| `toggle_catalog_item(item_id)` | int | `CatalogItem` | Toggle active/inactive status |
| `get_categories()` | — | list[Category] | Return all categories with multipliers |
| `update_category_multiplier(category_id, multiplier)` | int, float | `Category` | Update category multiplier value |

---

## SeedService

| Method | Inputs | Output | Purpose |
|---|---|---|---|
| `seed_database()` | — | None | Initialize all seed data if database is empty |
| `is_seeded()` | — | bool | Check if database already contains seed data |
