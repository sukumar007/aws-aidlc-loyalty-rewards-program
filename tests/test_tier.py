import pytest
from datetime import date
from app.services.tier_service import TierService
from app.services.transaction_service import TransactionService
from app.services.auth_service import AuthService
from app.models.category import Category
from app.models.tier_config import TierConfig
from app.extensions import db as _db


def _seed_tiers_and_cat(db):
    tiers = [
        TierConfig(name='Bronze',   min_spend=0,     max_spend=4999.99, sort_order=1, benefits_json='[]'),
        TierConfig(name='Silver',   min_spend=5000,  max_spend=14999.99,sort_order=2, benefits_json='[]'),
        TierConfig(name='Gold',     min_spend=15000, max_spend=29999.99,sort_order=3, benefits_json='[]'),
        TierConfig(name='Platinum', min_spend=30000, max_spend=None,    sort_order=4, benefits_json='[]'),
    ]
    for t in tiers:
        _db.session.add(t)
    cat = Category(name='Shopping', multiplier=1.5)
    _db.session.add(cat)
    _db.session.commit()
    return cat


def test_tier_for_spend_bronze(db):
    _seed_tiers_and_cat(db)
    tier = TierService.get_tier_for_spend(1000)
    assert tier.name == 'Bronze'


def test_tier_for_spend_silver(db):
    _seed_tiers_and_cat(db)
    tier = TierService.get_tier_for_spend(7500)
    assert tier.name == 'Silver'


def test_tier_for_spend_platinum(db):
    _seed_tiers_and_cat(db)
    tier = TierService.get_tier_for_spend(50000)
    assert tier.name == 'Platinum'


def test_tier_recalculation_upgrades(db):
    cat = _seed_tiers_and_cat(db)
    user, _ = AuthService.register_user('tier@example.com', 'Password1!', 'T', 'U')
    assert user.current_tier == 'Bronze'
    # Add enough spend to reach Silver
    TransactionService.add_transaction(user.id, 'Big Purchase', 5500, cat.id, date.today())
    _db.session.refresh(user)
    assert user.current_tier == 'Silver'


def test_tier_progress_not_platinum(db):
    _seed_tiers_and_cat(db)
    user, _ = AuthService.register_user('prog@example.com', 'Password1!', 'P', 'U')
    progress = TierService.get_tier_progress(user.id)
    assert progress['current_tier'] == 'Bronze'
    assert progress['next_tier'] == 'Silver'
    assert progress['spend_remaining'] == 5000.0


def test_tier_progress_platinum(db):
    cat = _seed_tiers_and_cat(db)
    user, _ = AuthService.register_user('plat@example.com', 'Password1!', 'P', 'U')
    TransactionService.add_transaction(user.id, 'Luxury', 35000, cat.id, date.today())
    _db.session.refresh(user)
    progress = TierService.get_tier_progress(user.id)
    assert progress['next_tier'] is None
    assert progress['progress_pct'] == 100
