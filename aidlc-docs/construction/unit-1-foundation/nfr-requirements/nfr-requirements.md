# NFR Requirements — Unit 1: Foundation
# PremiumCard Financial Services — Loyalty & Rewards Program

---

## Performance

| ID | Requirement |
|---|---|
| PERF-01 | Login and registration endpoints must respond within 500ms under normal load |
| PERF-02 | Database initialization (seed) must complete within 10 seconds on first run |
| PERF-03 | Session lookup on each request must add no more than 10ms overhead |

---

## Security

| ID | Requirement |
|---|---|
| SEC-01 | Passwords must be hashed using bcrypt with a minimum work factor of 12 |
| SEC-02 | Session cookies must be set with Secure=True (HTTPS), HttpOnly=True, SameSite=Lax |
| SEC-03 | All forms must include CSRF protection (Flask-WTF or equivalent) |
| SEC-04 | Login must implement brute-force protection: lock account for 15 minutes after 5 failed attempts |
| SEC-05 | Password reset tokens must be cryptographically random (secrets.token_urlsafe), 32 bytes minimum |
| SEC-06 | Reset tokens must expire after 1 hour |
| SEC-07 | No sensitive data (passwords, tokens) must appear in logs |
| SEC-08 | All protected routes must validate session on every request — no client-side trust |

---

## Reliability

| ID | Requirement |
|---|---|
| REL-01 | Database schema must be created automatically on first run (db.create_all()) |
| REL-02 | Seed data must be idempotent — safe to call on every startup |
| REL-03 | Application must start successfully even if seed data already exists |
| REL-04 | All database operations must use SQLAlchemy sessions with proper commit/rollback |

---

## Maintainability

| ID | Requirement |
|---|---|
| MAINT-01 | Application must use Flask application factory pattern (create_app()) |
| MAINT-02 | Configuration must be externalized in config.py with environment-based overrides |
| MAINT-03 | All models must use SQLAlchemy declarative base |
| MAINT-04 | Secret key must be configurable via environment variable (default to dev key for local use) |

---

## Usability

| ID | Requirement |
|---|---|
| USE-01 | All auth forms must display field-level validation errors inline |
| USE-02 | Flash messages must be displayed prominently after redirects |
| USE-03 | All pages must be responsive (Bootstrap 5 grid) |
| USE-04 | Navigation must clearly indicate the current user's name and role |
