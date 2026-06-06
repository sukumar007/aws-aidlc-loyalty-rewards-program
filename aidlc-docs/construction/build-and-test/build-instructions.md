# Build Instructions
# PremiumCard Financial Services — Loyalty & Rewards Program

## Prerequisites

| Requirement | Version | Notes |
|---|---|---|
| Python | 3.10+ | Check with `python --version` |
| pip | Latest | Check with `pip --version` |
| Git | Any | For version control |
| OS | Windows / macOS / Linux | Fully cross-platform |

**No external services required** — SQLite database is created automatically on first run.

---

## Build Steps

### 1. Clone / Navigate to Project

```bash
cd c:\AK\Projects\my-project
```

### 2. Create and Activate Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

**Expected output**: All packages install without errors. Key packages:
- Flask 3.x
- Flask-SQLAlchemy 3.x
- Flask-Login 0.6.x
- Flask-WTF 1.2.x
- Flask-Bcrypt 1.0.x
- pytest 8.x + pytest-flask 1.3.x

### 4. Configure Environment (Optional)

Default configuration works out of the box for local development. To override:

```bash
# Windows
set SECRET_KEY=your-secret-key
set FLASK_ENV=development

# macOS / Linux
export SECRET_KEY=your-secret-key
export FLASK_ENV=development
```

### 5. Run the Application

```bash
python run.py
```

**Expected output**:
```
INFO ... Seeding database...
INFO ... Database seeding complete.
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### 6. Verify Application Starts

Open browser to `http://localhost:5000`

**Expected**: Redirected to `/login` page with PremiumCard Rewards navbar.

---

## Pre-Seeded Accounts

| Role | Email | Password |
|---|---|---|
| Admin | admin@premiumcard.com | Admin1234! |
| Customer (Platinum) | emma.johnson@example.com | Customer1! |
| Customer (Gold) | liam.smith@example.com | Customer1! |
| Customer (Silver) | sofia.garcia@example.com | Customer1! |
| Customer (Bronze) | noah.brown@example.com | Customer1! |
| Customer (Bronze/New) | mia.davis@example.com | Customer1! |

---

## Build Artifacts

| Artifact | Location | Description |
|---|---|---|
| SQLite database | `instance/premiumcard.db` | Auto-created on first run |
| Python bytecode | `app/__pycache__/` | Auto-generated, gitignore |
| Virtual environment | `venv/` | Local only, gitignore |

---

## Troubleshooting

### `ModuleNotFoundError: No module named 'flask'`
Virtual environment not activated. Run `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (macOS/Linux).

### `Address already in use` on port 5000
Another process is using port 5000. Either stop it or run on a different port:
```bash
flask run --port 5001
```

### Database appears empty / seed data missing
Delete `instance/premiumcard.db` and restart — seeding runs automatically on first run.

### `CSRF token missing` errors in tests
Ensure `TestingConfig` has `WTF_CSRF_ENABLED = False` (already configured in `config.py`).
