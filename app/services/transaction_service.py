import logging
import math
from datetime import date, timedelta
from sqlalchemy import func
from app.extensions import db
from app.models.transaction import Transaction
from app.models.category import Category
from app.models.user import User

logger = logging.getLogger(__name__)


class TransactionService:

    @staticmethod
    def calculate_points(amount, multiplier):
        return math.floor(amount * multiplier)

    @staticmethod
    def add_transaction(user_id, merchant, amount, category_id, txn_date):
        if not merchant or not merchant.strip():
            return None, 'Merchant name is required.'
        try:
            amount = float(amount)
        except (TypeError, ValueError):
            return None, 'Invalid amount.'
        if amount <= 0 or amount > 99999.99:
            return None, 'Amount must be between $0.01 and $99,999.99.'
        if isinstance(txn_date, str):
            from datetime import datetime
            try:
                txn_date = datetime.strptime(txn_date, '%Y-%m-%d').date()
            except ValueError:
                return None, 'Invalid date format.'
        if txn_date > date.today():
            return None, 'Transaction date cannot be in the future.'

        category = Category.query.get(category_id)
        if not category:
            return None, 'Invalid category.'

        points = TransactionService.calculate_points(amount, category.multiplier)
        txn = Transaction(
            user_id=user_id,
            merchant=merchant.strip(),
            amount=amount,
            category_id=category_id,
            points_earned=points,
            date=txn_date,
        )
        db.session.add(txn)

        user = User.query.get(user_id)
        user.points_balance += points
        db.session.commit()

        from app.services.tier_service import TierService
        TierService.recalculate_user_tier(user_id)

        from app.services.notification_service import NotificationService
        NotificationService.check_and_notify_milestones(user_id, user.points_balance)

        logger.info('Transaction added: user=%s amount=%.2f points=%s', user_id, amount, points)
        return txn, None

    @staticmethod
    def get_transactions(user_id, category_id=None, date_range='all', page=1, per_page=20):
        query = Transaction.query.filter_by(user_id=user_id)
        if category_id:
            query = query.filter_by(category_id=category_id)
        today = date.today()
        if date_range == 'last_30':
            query = query.filter(Transaction.date >= today - timedelta(days=30))
        elif date_range == 'last_90':
            query = query.filter(Transaction.date >= today - timedelta(days=90))
        elif date_range == 'last_12m':
            query = query.filter(Transaction.date >= today - timedelta(days=365))
        query = query.order_by(Transaction.date.desc(), Transaction.created_at.desc())
        return query.paginate(page=page, per_page=per_page, error_out=False)

    @staticmethod
    def get_recent_transactions(user_id, limit=5):
        return (Transaction.query
                .filter_by(user_id=user_id)
                .order_by(Transaction.date.desc(), Transaction.created_at.desc())
                .limit(limit)
                .all())

    @staticmethod
    def get_annual_spend(user_id, year=None):
        if year is None:
            year = date.today().year
        result = db.session.query(func.sum(Transaction.amount)).filter(
            Transaction.user_id == user_id,
            func.strftime('%Y', Transaction.date) == str(year),
        ).scalar()
        return float(result or 0)

    @staticmethod
    def get_transaction_summary(user_id):
        today = date.today()
        month_start = date(today.year, today.month, 1)
        year_start = date(today.year, 1, 1)

        def _sum(col, since):
            r = db.session.query(func.sum(col)).filter(
                Transaction.user_id == user_id,
                Transaction.date >= since,
            ).scalar()
            return r or 0

        return {
            'monthly_points': int(_sum(Transaction.points_earned, month_start)),
            'ytd_points':     int(_sum(Transaction.points_earned, year_start)),
            'monthly_spend':  float(_sum(Transaction.amount, month_start)),
            'ytd_spend':      float(_sum(Transaction.amount, year_start)),
        }
