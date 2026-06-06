# Unit Test Execution Instructions
# PremiumCard Financial Services — Loyalty & Rewards Program

## Test Suite Overview

| Test File | Unit | Tests | Coverage Area |
|---|---|---|---|
| `tests/test_auth.py` | Unit 1 | 14 | Registration, login, brute-force, password reset, routes |
| `tests/test_transactions.py` | Unit 2 | 7 | Add transaction, points calc, filters, summary |
| `tests/test_tier.py` | Unit 2 | 6 | Tier determination, recalculation, progress |
| `tests/test_notifications.py` | Unit 2 | 5 | All notification types, milestone deduplication |
| `tests/test_rewards.py` | Unit 3 | 7 | Catalog browsing, redemption, insufficient points, inactive items |
| `tests/test_analytics.py` | Unit 4 | 4 | Spending aggregation, points by month, API endpoint |
| `tests/test_admin.py` | Unit 5 | 12 | Program overview, customer management, catalog CRUD, RBAC |
| **Total** | | **55** | |

---

## Prerequisites

Virtual environment activated and dependencies installed (see `build-instructions.md`).

---

## Run All Unit Tests

```bash
# From workspace root with venv activated
pytest tests/ -v
```

**Expected output**:
```
tests/test_auth.py::test_register_success PASSED
tests/test_auth.py::test_register_duplicate_email PASSED
...
55 passed in X.XXs
```

---

## Run Tests by Unit

```bash
# Unit 1: Foundation (auth)
pytest tests/test_auth.py -v

# Unit 2: Core Customer
pytest tests/test_transactions.py tests/test_tier.py tests/test_notifications.py -v

# Unit 3: Rewards
pytest tests/test_rewards.py -v

# Unit 4: Analytics
pytest tests/test_analytics.py -v

# Unit 5: Admin Portal
pytest tests/test_admin.py -v
```

---

## Run with Coverage Report

```bash
pip install pytest-cov
pytest tests/ --cov=app --cov-report=term-missing
```

**Target coverage**: 80%+ on service layer (`app/services/`)

---

## Run a Single Test

```bash
pytest tests/test_auth.py::test_register_success -v
```

---

## Test Configuration

Tests use `TestingConfig` (defined in `config.py`):
- In-memory SQLite database (isolated per test function)
- CSRF protection disabled
- bcrypt work factor reduced to 4 (faster tests)
- Each test function gets a clean database via `conftest.py` fixtures

---

## Interpreting Results

| Symbol | Meaning |
|---|---|
| `.` | Test passed |
| `F` | Test failed — review output for assertion error |
| `E` | Test errored — review output for exception |
| `s` | Test skipped |

---

## Fixing Failing Tests

1. Read the full failure output — pytest shows the exact assertion that failed
2. Check if the failure is in the test or the service being tested
3. Common causes:
   - Missing seed data in test (add `_seed_basics(db)` call)
   - Session not cleared between login calls (call `logout_user()` after `register_user()`)
   - Date-dependent logic (use `date.today()` not hardcoded dates)
4. Fix the issue and rerun: `pytest tests/ -v`
