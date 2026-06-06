import pytest
from app.services.auth_service import AuthService
from app.models.user import User


def test_register_success(db):
    user, error = AuthService.register_user('test@example.com', 'Password1!', 'Test', 'User')
    assert error is None
    assert user is not None
    assert user.email == 'test@example.com'
    assert user.role == 'customer'
    assert user.points_balance == 0
    assert user.current_tier == 'Bronze'


def test_register_duplicate_email(db):
    AuthService.register_user('dup@example.com', 'Password1!', 'A', 'B')
    user, error = AuthService.register_user('dup@example.com', 'Password1!', 'C', 'D')
    assert user is None
    assert 'already exists' in error


def test_register_short_password(db):
    user, error = AuthService.register_user('short@example.com', 'abc', 'A', 'B')
    assert user is None
    assert '8 characters' in error


def test_register_invalid_email(db):
    user, error = AuthService.register_user('notanemail', 'Password1!', 'A', 'B')
    assert user is None
    assert 'Invalid email' in error


def test_login_success(db):
    AuthService.register_user('login@example.com', 'Password1!', 'Login', 'User')
    # Need to log out first since register logs in
    from flask_login import logout_user
    logout_user()
    user, error = AuthService.authenticate_user('login@example.com', 'Password1!')
    assert error is None
    assert user is not None


def test_login_wrong_password(db):
    AuthService.register_user('wrong@example.com', 'Password1!', 'A', 'B')
    from flask_login import logout_user
    logout_user()
    user, error = AuthService.authenticate_user('wrong@example.com', 'WrongPass!')
    assert user is None
    assert 'Invalid' in error


def test_login_unknown_email(db):
    user, error = AuthService.authenticate_user('nobody@example.com', 'Password1!')
    assert user is None
    assert 'Invalid' in error


def test_brute_force_lockout(db):
    AuthService.register_user('lock@example.com', 'Password1!', 'Lock', 'User')
    from flask_login import logout_user
    logout_user()
    for _ in range(5):
        AuthService.authenticate_user('lock@example.com', 'WrongPass!')
    user, error = AuthService.authenticate_user('lock@example.com', 'Password1!')
    assert user is None
    assert 'locked' in error.lower()


def test_password_reset_token_generation(db):
    AuthService.register_user('reset@example.com', 'Password1!', 'Reset', 'User')
    from flask_login import logout_user
    logout_user()
    token = AuthService.generate_reset_token('reset@example.com')
    assert token is not None
    assert len(token) > 20


def test_password_reset_unknown_email(db):
    token = AuthService.generate_reset_token('nobody@example.com')
    assert token is None


def test_password_reset_flow(db):
    AuthService.register_user('flow@example.com', 'OldPass1!', 'Flow', 'User')
    from flask_login import logout_user
    logout_user()
    token = AuthService.generate_reset_token('flow@example.com')
    user = AuthService.validate_reset_token(token)
    assert user is not None
    success, error = AuthService.reset_password(user, 'NewPass1!')
    assert success is True
    # Old token should be invalidated
    assert AuthService.validate_reset_token(token) is None


def test_register_route(client):
    response = client.post('/register', data={
        'first_name': 'Route',
        'last_name': 'Test',
        'email': 'route@example.com',
        'password': 'Password1!',
        'confirm_password': 'Password1!',
        'csrf_token': 'test',
    }, follow_redirects=True)
    assert response.status_code == 200


def test_login_route_get(client):
    response = client.get('/login')
    assert response.status_code == 200
    assert b'Sign In' in response.data


def test_register_route_get(client):
    response = client.get('/register')
    assert response.status_code == 200
    assert b'Create Your Account' in response.data
