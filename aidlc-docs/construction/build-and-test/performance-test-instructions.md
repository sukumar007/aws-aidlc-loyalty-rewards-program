# Performance Test Instructions
# PremiumCard Financial Services — Loyalty & Rewards Program

## Performance Requirements (from NFR-11, NFR-12)

| Metric | Target | Scope |
|---|---|---|
| Page load time | < 2 seconds | All views, up to 1,000 customers |
| Dashboard load | < 1 second | Single customer dashboard |
| Transaction list | < 1 second | Up to 500 transactions per customer |
| Analytics API | < 500ms | Aggregation queries |
| Concurrent users | 1,000 accounts | Supported scale |

---

## Tool: pytest-benchmark (Lightweight)

For service-layer performance testing without external tools:

```bash
pip install pytest-benchmark
```

### Service Benchmark Tests

```python
# tests/test_performance.py
def test_tier_progress_performance(benchmark, db):
    # Setup: customer with 200 transactions
    # benchmark: TierService.get_tier_progress(user_id)
    result = benchmark(TierService.get_tier_progress, user_id)
    assert result is not None

def test_analytics_spending_performance(benchmark, db):
    # benchmark: AnalyticsService.get_spending_by_category(user_id, 'all')
    result = benchmark(AnalyticsService.get_spending_by_category, user_id, 'all')
    assert len(result) > 0
```

```bash
pytest tests/test_performance.py --benchmark-only -v
```

---

## Tool: locust (Load Testing)

For HTTP-level load testing:

```bash
pip install locust
```

### Locustfile (locustfile.py)

```python
from locust import HttpUser, task, between

class CustomerUser(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        self.client.post('/login', data={
            'email': 'emma.johnson@example.com',
            'password': 'Customer1!',
        })

    @task(3)
    def view_dashboard(self):
        self.client.get('/dashboard')

    @task(2)
    def view_transactions(self):
        self.client.get('/transactions')

    @task(1)
    def view_catalog(self):
        self.client.get('/catalog')

    @task(1)
    def view_analytics(self):
        self.client.get('/analytics')
```

### Run Load Test

```bash
# Start app first: python run.py
locust --headless -u 50 -r 5 --run-time 60s --host http://localhost:5000
```

**Parameters**:
- `-u 50` — 50 concurrent users
- `-r 5` — ramp up 5 users/second
- `--run-time 60s` — run for 60 seconds

### Expected Results

| Endpoint | Target p95 | Target Error Rate |
|---|---|---|
| GET /dashboard | < 500ms | < 1% |
| GET /transactions | < 800ms | < 1% |
| GET /catalog | < 300ms | < 1% |
| GET /analytics | < 1000ms | < 1% |

---

## Database Query Performance

Key queries to monitor with SQLite EXPLAIN QUERY PLAN:

```python
# Verify indexes are used for common queries
from app.extensions import db
from app.models.transaction import Transaction
from sqlalchemy import text

# Check annual spend query uses index
result = db.session.execute(text(
    "EXPLAIN QUERY PLAN SELECT SUM(amount) FROM transactions "
    "WHERE user_id = 1 AND strftime('%Y', date) = '2025'"
))
```

**Expected**: Query plan shows index scan on `user_id`, not full table scan.

---

## Performance Optimization Notes

For this local Flask/SQLite application at the target scale (1,000 customers):

- SQLite handles up to ~100 concurrent reads efficiently
- All aggregation queries use `func.sum()` at DB level (not Python iteration)
- Dashboard loads 5 recent transactions (not full history)
- Analytics uses date-range filtering to limit result sets
- No N+1 query issues — relationships loaded with `lazy='dynamic'` or explicit joins
