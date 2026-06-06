import pytest
from app.services.admin_service import AdminService
from app.services.auth_service import AuthService
from app.services.transaction_service import TransactionService
from app.models.category import Category
from app.models.tier_config import TierConfig
from app.models.catalog_item import CatalogItem
from app.extensions import db as _db
from datetime import date


def _seed_basics(db):
    cat = Category(name='Dining', multiplier=3.0)
    _db.session.add(cat)
    tier = TierConfig(name='Bronze', min_spend=0, max_spend=4999.99,
                      sort_order=1, benefits_json='[]')
    _db.session.add(tier)
    _db.session.commit()
    return cat


def test_get_program_overview_empty(db):
    overview = AdminService.get_program_overview()
    assert overview['total_customers'] == 0
    assert overview['total_points_issued'] == 0
    assert overview['total_redemptions'] == 0


def test_get_program_overview_with_data(db):
    cat = _seed_basics(db)
    user, _ = AuthService.register_user('cust@example.com', 'Password1!', 'C', 'U')
    TransactionService.add_transaction(user.id, 'Restaurant', 100, cat.id, date.today())
    overview = AdminService.get_program_overview()
    assert overview['total_customers'] == 1
    assert overview['total_points_issued'] == 300


def test_get_all_customers(db):
    _seed_basics(db)
    AuthService.register_user('a@example.com', 'Password1!', 'Alice', 'A')
    AuthService.register_user('b@example.com', 'Password1!', 'Bob', 'B')
    pagination = AdminService.get_all_customers()
    assert pagination.total == 2


def test_get_all_customers_search(db):
    _seed_basics(db)
    AuthService.register_user('alice@example.com', 'Password1!', 'Alice', 'Smith')
    AuthService.register_user('bob@example.com', 'Password1!', 'Bob', 'Jones')
    pagination = AdminService.get_all_customers(search='alice')
    assert pagination.total == 1
    assert pagination.items[0].first_name == 'Alice'


def test_get_customer_profile(db):
    _seed_basics(db)
    user, _ = AuthService.register_user('profile@example.com', 'Password1!', 'P', 'U')
    profile = AdminService.get_customer_profile(user.id)
    assert profile is not None
    assert profile['user'].email == 'profile@example.com'


def test_add_catalog_item(db):
    item = AdminService.add_catalog_item('Test Reward', 'A test reward', 'Cashback', 1000)
    assert item.id is not None
    assert item.is_active is True
    assert item.points_cost == 1000


def test_update_catalog_item(db):
    item = AdminService.add_catalog_item('Old Name', 'Desc', 'Cashback', 1000)
    updated = AdminService.update_catalog_item(item.id, 'New Name', 'Desc', 'Travel', 2000)
    assert updated.name == 'New Name'
    assert updated.category == 'Travel'
    assert updated.points_cost == 2000


def test_toggle_catalog_item(db):
    item = AdminService.add_catalog_item('Toggle', 'Desc', 'Cashback', 500)
    assert item.is_active is True
    toggled = AdminService.toggle_catalog_item(item.id)
    assert toggled.is_active is False
    reactivated = AdminService.toggle_catalog_item(item.id)
    assert reactivated.is_active is True


def test_update_category_multiplier_valid(db):
    _seed_basics(db)
    cat = Category.query.filter_by(name='Dining').first()
    updated, error = AdminService.update_category_multiplier(cat.id, 2.5)
    assert error is None
    assert updated.multiplier == 2.5


def test_update_category_multiplier_out_of_range(db):
    _seed_basics(db)
    cat = Category.query.filter_by(name='Dining').first()
    result, error = AdminService.update_category_multiplier(cat.id, 10.0)
    assert result is None
    assert error is not None


def test_admin_dashboard_requires_admin_role(client, db):
    _seed_basics(db)
    # Register as customer
    client.post('/register', data={
        'first_name': 'C', 'last_name': 'U',
        'email': 'cust2@example.com', 'password': 'Password1!',
        'confirm_password': 'Password1!', 'csrf_token': 'test',
    })
    resp = client.get('/admin/dashboard', follow_redirects=False)
    assert resp.status_code in (302, 403)
