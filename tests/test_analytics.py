import pytest
from datetime import date
from app.services.analytics_service import AnalyticsService
from app.services.auth_service import AuthService
from app.services.transaction_service import TransactionService
from app.models.category import Category
from app.models.tier_config import TierConfig
from app.extensions import db as _db


def _seed(db):
    cat = Category(name='Dining', multiplier=3.0)
    _db.session.add(cat)
    tier = TierConfig(name='Bronze', min_spend=0, max_spend=4999.99,
                      sort_order=1, benefits_json='[]')
    _db.session.add(tier)
    _db.session.commit()
    return cat


def test_spending_by_category(db):
    cat = _seed(db)
    user, _ = AuthService.register_user('analytics@example.com', 'Password1!', 'A', 'U')
    TransactionService.add_transaction(user.id, 'Restaurant', 100, cat.id, date.today())
    TransactionService.add_transaction(user.id, 'Cafe', 50, cat.id, date.today())
    data = AnalyticsService.get_spending_by_category(user.id, 'all')
    assert len(data) == 1
    assert data[0]['category'] == 'Dining'
    assert data[0]['total'] == 150.0


def test_points_by_month(db):
    cat = _seed(db)
    user, _ = AuthService.register_user('points_month@example.com', 'Password1!', 'P', 'U')
    TransactionService.add_transaction(user.id, 'Restaurant', 100, cat.id, date.today())
    data = AnalyticsService.get_points_by_month(user.id, 'all')
    assert len(data) >= 1
    assert data[-1]['points'] == 300


def test_spending_empty(db):
    _seed(db)
    user, _ = AuthService.register_user('empty@example.com', 'Password1!', 'E', 'U')
    data = AnalyticsService.get_spending_by_category(user.id, 'all')
    assert data == []


def test_analytics_api_endpoint(client, db):
    _seed(db)
    # Register and login
    client.post('/register', data={
        'first_name': 'Api', 'last_name': 'User',
        'email': 'api@example.com', 'password': 'Password1!',
        'confirm_password': 'Password1!', 'csrf_token': 'test',
    })
    resp = client.get('/api/analytics/spending?date_range=all')
    assert resp.status_code == 200
    assert resp.is_json
