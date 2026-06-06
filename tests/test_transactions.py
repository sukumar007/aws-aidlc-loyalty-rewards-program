import pytest
from datetime import date
from app.services.transaction_service import TransactionService
from app.services.auth_service import AuthService
from app.models.category import Category
from app.models.tier_config import TierConfig
from app.extensions import db as _db


def _seed_basics(db):
    cat = Category(name='Dining', multiplier=3.0)
    _db.session.add(cat)
    tier = TierConfig(name='Bronze', min_spend=0, max_spend=4999.99,
                      sort_order=1, benefits_json='["Basic benefits"]')
    _db.session.add(tier)
    _db.session.commit()
    return cat


def test_calculate_points():
    assert TransactionService.calculate_points(100.0, 3.0) == 300
    assert TransactionService.calculate_points(33.33, 3.0) == 99   # floor
    assert TransactionService.calculate_points(10.0, 1.5) == 15


def test_add_transaction_success(db):
    cat = _seed_basics(db)
    user, _ = AuthService.register_user('txn@example.com', 'Password1!', 'T', 'U')
    txn, error = TransactionService.add_transaction(
        user.id, 'Test Merchant', 50.0, cat.id, date.today()
    )
    assert error is None
    assert txn is not None
    assert txn.points_earned == 150
    assert user.points_balance == 150


def test_add_transaction_invalid_amount(db):
    cat = _seed_basics(db)
    user, _ = AuthService.register_user('txn2@example.com', 'Password1!', 'T', 'U')
    txn, error = TransactionService.add_transaction(user.id, 'Merchant', -10, cat.id, date.today())
    assert txn is None
    assert error is not None


def test_add_transaction_future_date(db):
    from datetime import timedelta
    cat = _seed_basics(db)
    user, _ = AuthService.register_user('txn3@example.com', 'Password1!', 'T', 'U')
    future = date.today() + timedelta(days=1)
    txn, error = TransactionService.add_transaction(user.id, 'Merchant', 50, cat.id, future)
    assert txn is None
    assert 'future' in error.lower()


def test_get_transactions_filter(db):
    cat = _seed_basics(db)
    user, _ = AuthService.register_user('filter@example.com', 'Password1!', 'F', 'U')
    TransactionService.add_transaction(user.id, 'M1', 50, cat.id, date.today())
    TransactionService.add_transaction(user.id, 'M2', 30, cat.id, date.today())
    pagination = TransactionService.get_transactions(user.id)
    assert pagination.total == 2


def test_get_transaction_summary(db):
    cat = _seed_basics(db)
    user, _ = AuthService.register_user('summary@example.com', 'Password1!', 'S', 'U')
    TransactionService.add_transaction(user.id, 'M', 100, cat.id, date.today())
    summary = TransactionService.get_transaction_summary(user.id)
    assert summary['monthly_points'] == 300
    assert summary['ytd_points'] == 300
    assert summary['monthly_spend'] == 100.0
