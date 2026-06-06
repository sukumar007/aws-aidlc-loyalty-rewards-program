import secrets
import logging
from datetime import datetime, timezone, timedelta
from functools import wraps

from flask import session, redirect, url_for, abort
from flask_login import current_user, login_user, logout_user

from app.extensions import db, bcrypt
from app.models.user import User

logger = logging.getLogger(__name__)


class AuthService:

    @staticmethod
    def register_user(email, password, first_name, last_name):
        email = email.strip().lower()
        if not email or '@' not in email:
            return None, 'Invalid email format.'
        if len(password) < 8:
            return None, 'Password must be at least 8 characters.'
        if not first_name.strip() or not last_name.strip():
            return None, 'First and last name are required.'
        if User.query.filter_by(email=email).first():
            return None, 'An account with that email already exists.'

        password_hash = bcrypt.generate_password_hash(password).decode('utf-8')
        user = User(
            email=email,
            password_hash=password_hash,
            first_name=first_name.strip(),
            last_name=last_name.strip(),
            role='customer',
        )
        db.session.add(user)
        db.session.commit()
        logger.info('New user registered: id=%s', user.id)

        from app.services.notification_service import NotificationService
        NotificationService.notify_welcome(user.id)

        login_user(user, remember=False)
        return user, None

    @staticmethod
    def authenticate_user(email, password):
        email = email.strip().lower()
        user = User.query.filter_by(email=email).first()
        if not user:
            return None, 'Invalid email or password.'

        now = datetime.now(timezone.utc)
        if user.locked_until:
            locked_until = user.locked_until
            if locked_until.tzinfo is None:
                locked_until = locked_until.replace(tzinfo=timezone.utc)
            if now < locked_until:
                remaining = int((locked_until - now).total_seconds() // 60) + 1
                return None, f'Account locked. Try again in {remaining} minute(s).'

        if not bcrypt.check_password_hash(user.password_hash, password):
            user.failed_login_attempts += 1
            if user.failed_login_attempts >= 5:
                user.locked_until = now + timedelta(minutes=15)
                logger.warning('Account locked after failed attempts: id=%s', user.id)
            db.session.commit()
            return None, 'Invalid email or password.'

        user.failed_login_attempts = 0
        user.locked_until = None
        db.session.commit()
        login_user(user, remember=False)
        logger.info('User logged in: id=%s role=%s', user.id, user.role)
        return user, None

    @staticmethod
    def logout_user_session():
        logger.info('User logged out: id=%s', current_user.get_id())
        logout_user()

    @staticmethod
    def generate_reset_token(email):
        email = email.strip().lower()
        user = User.query.filter_by(email=email).first()
        if not user:
            return None
        token = secrets.token_urlsafe(32)
        user.reset_token = token
        user.reset_token_expiry = datetime.now(timezone.utc) + timedelta(hours=1)
        db.session.commit()
        return token

    @staticmethod
    def validate_reset_token(token):
        user = User.query.filter_by(reset_token=token).first()
        if not user:
            return None
        expiry = user.reset_token_expiry
        if expiry is None:
            return None
        if expiry.tzinfo is None:
            expiry = expiry.replace(tzinfo=timezone.utc)
        if datetime.now(timezone.utc) > expiry:
            return None
        return user

    @staticmethod
    def reset_password(user, new_password):
        if len(new_password) < 8:
            return False, 'Password must be at least 8 characters.'
        user.password_hash = bcrypt.generate_password_hash(new_password).decode('utf-8')
        user.reset_token = None
        user.reset_token_expiry = None
        db.session.commit()
        return True, None


def require_role(role):
    def decorator(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            if not current_user.is_authenticated:
                return redirect(url_for('auth.login'))
            if current_user.role != role:
                abort(403)
            return f(*args, **kwargs)
        return decorated
    return decorator
