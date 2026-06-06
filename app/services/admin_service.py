import logging
from sqlalchemy import func
from app.extensions import db
from app.models.user import User
from app.models.transaction import Transaction
from app.models.redemption import Redemption
from app.models.notification import Notification
from app.models.catalog_item import CatalogItem
from app.models.category import Category

logger = logging.getLogger(__name__)


class AdminService:

    @staticmethod
    def get_program_overview():
        total_customers = User.query.filter_by(role='customer').count()
        total_points_issued = db.session.query(func.sum(Transaction.points_earned)).scalar() or 0
        total_redemptions = Redemption.query.count()
        total_points_redeemed = db.session.query(func.sum(Redemption.points_spent)).scalar() or 0

        tier_dist = (db.session.query(User.current_tier, func.count(User.id))
                     .filter_by(role='customer')
                     .group_by(User.current_tier)
                     .all())

        top_categories = (db.session.query(
                              Category.name,
                              func.sum(Transaction.amount).label('total'),
                              func.count(Transaction.id).label('count'),
                          )
                          .join(Category, Transaction.category_id == Category.id)
                          .group_by(Category.name)
                          .order_by(func.sum(Transaction.amount).desc())
                          .limit(5).all())

        return {
            'total_customers': total_customers,
            'total_points_issued': int(total_points_issued),
            'total_redemptions': total_redemptions,
            'total_points_redeemed': int(total_points_redeemed),
            'tier_distribution': {t: c for t, c in tier_dist},
            'top_categories': [
                {'name': r.name, 'total': round(float(r.total), 2), 'count': r.count}
                for r in top_categories
            ],
        }

    @staticmethod
    def get_all_customers(search=None, page=1, per_page=20):
        query = User.query.filter_by(role='customer')
        if search:
            term = f'%{search}%'
            query = query.filter(
                (User.first_name.ilike(term)) |
                (User.last_name.ilike(term)) |
                (User.email.ilike(term))
            )
        query = query.order_by(User.created_at.desc())
        return query.paginate(page=page, per_page=per_page, error_out=False)

    @staticmethod
    def get_customer_profile(user_id):
        user = User.query.get(user_id)
        if not user or user.role != 'customer':
            return None
        transactions = (Transaction.query.filter_by(user_id=user_id)
                        .order_by(Transaction.date.desc()).limit(50).all())
        redemptions = (Redemption.query.filter_by(user_id=user_id)
                       .order_by(Redemption.redeemed_at.desc()).all())
        notifications = (Notification.query.filter_by(user_id=user_id)
                         .order_by(Notification.created_at.desc()).limit(20).all())
        return {
            'user': user,
            'transactions': transactions,
            'redemptions': redemptions,
            'notifications': notifications,
        }

    @staticmethod
    def add_catalog_item(name, description, category, points_cost):
        item = CatalogItem(name=name, description=description,
                           category=category, points_cost=int(points_cost), is_active=True)
        db.session.add(item)
        db.session.commit()
        return item

    @staticmethod
    def update_catalog_item(item_id, name, description, category, points_cost):
        item = CatalogItem.query.get(item_id)
        if not item:
            return None
        item.name = name
        item.description = description
        item.category = category
        item.points_cost = int(points_cost)
        db.session.commit()
        return item

    @staticmethod
    def toggle_catalog_item(item_id):
        item = CatalogItem.query.get(item_id)
        if not item:
            return None
        item.is_active = not item.is_active
        db.session.commit()
        return item

    @staticmethod
    def get_categories():
        return Category.query.order_by(Category.name).all()

    @staticmethod
    def update_category_multiplier(category_id, multiplier):
        try:
            multiplier = float(multiplier)
        except (TypeError, ValueError):
            return None, 'Invalid multiplier value.'
        if multiplier < 1.0 or multiplier > 5.0:
            return None, 'Multiplier must be between 1.0 and 5.0.'
        cat = Category.query.get(category_id)
        if not cat:
            return None, 'Category not found.'
        cat.multiplier = multiplier
        db.session.commit()
        logger.info('Category multiplier updated: %s -> %.1fx', cat.name, multiplier)
        return cat, None
