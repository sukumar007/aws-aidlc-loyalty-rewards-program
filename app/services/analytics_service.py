from datetime import date, timedelta
from sqlalchemy import func
from app.extensions import db
from app.models.transaction import Transaction
from app.models.category import Category
from app.models.redemption import Redemption
from app.models.catalog_item import CatalogItem


def _date_filter(date_range):
    today = date.today()
    if date_range == 'last_30':
        return today - timedelta(days=30)
    elif date_range == 'last_90':
        return today - timedelta(days=90)
    elif date_range == 'last_12m':
        return today - timedelta(days=365)
    return None  # all time


class AnalyticsService:

    @staticmethod
    def get_spending_by_category(user_id, date_range='last_12m'):
        since = _date_filter(date_range)
        query = (db.session.query(
                    Category.name,
                    func.sum(Transaction.amount).label('total'),
                    func.sum(Transaction.points_earned).label('points'),
                 )
                 .join(Category, Transaction.category_id == Category.id)
                 .filter(Transaction.user_id == user_id))
        if since:
            query = query.filter(Transaction.date >= since)
        rows = query.group_by(Category.name).order_by(func.sum(Transaction.amount).desc()).all()
        total_spend = sum(r.total for r in rows) or 1
        return [
            {
                'category': r.name,
                'total': round(float(r.total), 2),
                'points': int(r.points),
                'pct': round(float(r.total) / total_spend * 100, 1),
            }
            for r in rows
        ]

    @staticmethod
    def get_points_by_month(user_id, date_range='last_12m'):
        since = _date_filter(date_range)
        query = (db.session.query(
                    func.strftime('%Y-%m', Transaction.date).label('month'),
                    func.sum(Transaction.points_earned).label('points'),
                 )
                 .filter(Transaction.user_id == user_id))
        if since:
            query = query.filter(Transaction.date >= since)
        rows = query.group_by('month').order_by('month').all()
        return [{'month': r.month, 'points': int(r.points)} for r in rows]

    @staticmethod
    def get_redemption_list(user_id):
        rows = (Redemption.query
                .filter_by(user_id=user_id)
                .order_by(Redemption.redeemed_at.desc())
                .all())
        return [
            {
                'date': r.redeemed_at.strftime('%b %d, %Y'),
                'item': r.catalog_item.name,
                'category': r.catalog_item.category,
                'points': r.points_spent,
            }
            for r in rows
        ]
