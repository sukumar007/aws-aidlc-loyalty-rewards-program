# Tech Stack Decisions — Unit 1: Foundation
# PremiumCard Financial Services — Loyalty & Rewards Program

---

## Core Framework

| Decision | Choice | Rationale |
|---|---|---|
| Web framework | Flask 3.x | Specified in requirements; lightweight, flexible, well-suited for monolith |
| ORM | SQLAlchemy 2.x via Flask-SQLAlchemy | Specified in requirements; declarative models, clean query API |
| Database | SQLite (file-based) | Specified in requirements; zero external dependencies, persists between restarts |
| Template engine | Jinja2 (Flask built-in) | Server-side rendering; no build tools required |

---

## Authentication & Security

| Decision | Choice | Rationale |
|---|---|---|
| Password hashing | Flask-Bcrypt (bcrypt) | Industry standard adaptive hashing; work factor 12 |
| Session management | Flask server-side sessions (signed cookie) | Built-in, no Redis dependency; sufficient for local/small scale |
| CSRF protection | Flask-WTF | Integrates with Flask forms; transparent CSRF token injection |
| Login management | Flask-Login | Handles session user loading, login_required decorator, current_user proxy |

---

## Frontend

| Decision | Choice | Rationale |
|---|---|---|
| CSS framework | Bootstrap 5 (CDN) | Responsive grid, components; no build tools; specified in requirements |
| Icons | Bootstrap Icons (CDN) | Consistent with Bootstrap 5; no additional dependency |
| Charts | Chart.js (CDN) | Specified in requirements; lightweight, no build tools |
| Custom CSS | Single main.css file | Minimal custom styles on top of Bootstrap |

---

## Python Dependencies (requirements.txt)

```
Flask>=3.0.0
Flask-SQLAlchemy>=3.1.0
Flask-Login>=0.6.3
Flask-WTF>=1.2.1
Flask-Bcrypt>=1.0.1
WTForms>=3.1.2
pytest>=8.0.0
pytest-flask>=1.3.0
```

---

## Configuration Strategy

| Config Key | Dev Default | Override Via |
|---|---|---|
| SECRET_KEY | 'dev-secret-key-change-in-prod' | ENV: SECRET_KEY |
| SQLALCHEMY_DATABASE_URI | 'sqlite:///premiumcard.db' | ENV: DATABASE_URL |
| WTF_CSRF_ENABLED | True | ENV: WTF_CSRF_ENABLED |
| BCRYPT_LOG_ROUNDS | 12 | ENV: BCRYPT_LOG_ROUNDS |
| SESSION_COOKIE_HTTPONLY | True | Fixed |
| SESSION_COOKIE_SAMESITE | 'Lax' | Fixed |
