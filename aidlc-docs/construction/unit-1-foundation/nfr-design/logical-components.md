# Logical Components — Unit 1: Foundation
# PremiumCard Financial Services — Loyalty & Rewards Program

---

## Component: Flask Extensions (app/extensions.py)

**Purpose**: Centralizes all Flask extension instances to avoid circular imports.

**Contains**:
- `db = SQLAlchemy()` — ORM instance
- `login_manager = LoginManager()` — session/user management
- `bcrypt = Bcrypt()` — password hashing
- `csrf = CSRFProtect()` — CSRF protection

**Pattern**: All extensions initialized without app, then bound via `init_app()` in `create_app()`.

---

## Component: Configuration (config.py)

**Purpose**: Environment-based configuration management.

**Classes**:
- `DevelopmentConfig` — DEBUG=True, SQLite local file, dev secret key
- `TestingConfig` — TESTING=True, in-memory SQLite, CSRF disabled
- `ProductionConfig` — DEBUG=False, reads from environment variables
- `config` dict mapping name → class; default = DevelopmentConfig

---

## Component: SQLAlchemy Models (app/models/)

**Purpose**: ORM model definitions. All inherit from `db.Model`.

**Files**:
- `user.py` — User model + `failed_login_attempts`, `locked_until` fields
- `category.py` — Category model
- `tier_config.py` — TierConfig model
- `catalog_item.py` — CatalogItem model (schema only, data in Unit 3)
- `transaction.py` — Transaction model (schema only, logic in Unit 2)
- `redemption.py` — Redemption model (schema only, logic in Unit 3)
- `notification.py` — Notification model (schema only, logic in Unit 2)
- `__init__.py` — imports all models so db.create_all() discovers them

---

## Component: AuthService (app/services/auth_service.py)

**Purpose**: All authentication and session business logic.

**Dependencies**: User model, db, bcrypt, Flask session, NotificationService

---

## Component: SeedService (app/services/seed_service.py)

**Purpose**: One-time database initialization.

**Dependencies**: All models, db, bcrypt (for admin password hash)

---

## Component: Auth Blueprint (app/routes/auth.py)

**Purpose**: HTTP route handlers for auth flows. Thin — delegates to AuthService.

**Routes**: `/register`, `/login`, `/logout`, `/password-reset`, `/password-reset/<token>`

---

## Component: Base Template (app/templates/base.html)

**Purpose**: Master layout with navbar, flash messages, Bootstrap 5, Chart.js CDN links.

**Blocks**: `title`, `content`, `scripts`

---

## Component: Error Templates (app/templates/errors/)

**Purpose**: User-friendly error pages for 403, 404, 500.
