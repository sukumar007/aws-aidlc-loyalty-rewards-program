import pytest
from app.services.rewards_service import RewardsService
from app.services.auth_service import AuthService
from app.models.catalog_item import CatalogItem
from app.extensions import db as _db


def _seed_item(db, points_cost=2500, is_active=True):
    item = CatalogItem(
        name='$25 Statement Credit',
        description='Test reward',
        category='Cashback',
        points_cost=points_cost,
        is_active=is_active,
    )
    _db.session.add(item)
    _db.session.commit()
    return item


def test_get_catalog_items_active_only(db):
    _seed_item(db, is_active=True)
    _seed_item(db, is_active=False)
    items = RewardsService.get_catalog_items()
    assert all(i.is_active for i in items)
    assert len(items) == 1


def test_get_catalog_items_category_filter(db):
    _seed_item(db)
    travel = CatalogItem(name='Flight', description='Flight voucher',
                         category='Travel', points_cost=15000, is_active=True)
    _db.session.add(travel)
    _db.session.commit()
    cashback = RewardsService.get_catalog_items(category='Cashback')
    assert all(i.category == 'Cashback' for i in cashback)


def test_redeem_success(db):
    item = _seed_item(db, points_cost=2500)
    user, _ = AuthService.register_user('redeem@example.com', 'Password1!', 'R', 'U')
    user.points_balance = 5000
    _db.session.commit()
    redemption, error = RewardsService.redeem_item(user.id, item.id)
    assert error is None
    assert redemption is not None
    assert user.points_balance == 2500


def test_redeem_insufficient_points(db):
    item = _seed_item(db, points_cost=10000)
    user, _ = AuthService.register_user('broke@example.com', 'Password1!', 'B', 'U')
    user.points_balance = 500
    _db.session.commit()
    redemption, error = RewardsService.redeem_item(user.id, item.id)
    assert redemption is None
    assert 'Insufficient' in error


def test_redeem_inactive_item(db):
    item = _seed_item(db, is_active=False)
    user, _ = AuthService.register_user('inactive@example.com', 'Password1!', 'I', 'U')
    user.points_balance = 99999
    _db.session.commit()
    redemption, error = RewardsService.redeem_item(user.id, item.id)
    assert redemption is None
    assert 'no longer available' in error


def test_redemption_history(db):
    item = _seed_item(db, points_cost=2500)
    user, _ = AuthService.register_user('hist@example.com', 'Password1!', 'H', 'U')
    user.points_balance = 10000
    _db.session.commit()
    RewardsService.redeem_item(user.id, item.id)
    history = RewardsService.get_redemption_history(user.id)
    assert len(history) == 1
    assert history[0].points_spent == 2500


def test_points_not_deducted_on_inactive(db):
    item = _seed_item(db, points_cost=2500, is_active=False)
    user, _ = AuthService.register_user('safe@example.com', 'Password1!', 'S', 'U')
    user.points_balance = 5000
    _db.session.commit()
    RewardsService.redeem_item(user.id, item.id)
    assert user.points_balance == 5000
