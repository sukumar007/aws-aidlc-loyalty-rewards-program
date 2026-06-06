import logging
from app.extensions import db
from app.models.catalog_item import CatalogItem
from app.models.redemption import Redemption
from app.models.user import User

logger = logging.getLogger(__name__)


class RewardsService:

    @staticmethod
    def get_catalog_items(category=None, include_inactive=False):
        query = CatalogItem.query
        if not include_inactive:
            query = query.filter_by(is_active=True)
        if category:
            query = query.filter_by(category=category)
        return query.order_by(CatalogItem.category, CatalogItem.points_cost).all()

    @staticmethod
    def get_catalog_item(item_id):
        return CatalogItem.query.get(item_id)

    @staticmethod
    def redeem_item(user_id, item_id):
        item = CatalogItem.query.get(item_id)
        if not item:
            return None, 'Item not found.'
        if not item.is_active:
            return None, 'This item is no longer available.'
        user = User.query.get(user_id)
        if user.points_balance < item.points_cost:
            shortfall = item.points_cost - user.points_balance
            return None, f'Insufficient points. You need {shortfall:,} more points.'
        user.points_balance -= item.points_cost
        redemption = Redemption(
            user_id=user_id,
            catalog_item_id=item_id,
            points_spent=item.points_cost,
        )
        db.session.add(redemption)
        db.session.commit()
        from app.services.notification_service import NotificationService
        NotificationService.notify_redemption(user_id, item.name, item.points_cost)
        logger.info('Redemption: user=%s item=%s points=%s', user_id, item_id, item.points_cost)
        return redemption, None

    @staticmethod
    def get_redemption_history(user_id):
        return (Redemption.query
                .filter_by(user_id=user_id)
                .order_by(Redemption.redeemed_at.desc())
                .all())

    @staticmethod
    def get_user_points_balance(user_id):
        user = User.query.get(user_id)
        return user.points_balance if user else 0
