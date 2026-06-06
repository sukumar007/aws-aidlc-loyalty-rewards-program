import logging
from datetime import date
from sqlalchemy import func
from app.extensions import db
from app.models.user import User
from app.models.tier_config import TierConfig
from app.models.transaction import Transaction

logger = logging.getLogger(__name__)


class TierService:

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
    def get_tier_for_spend(annual_spend):
        tier = (TierConfig.query
                .filter(TierConfig.min_spend <= annual_spend)
                .filter(
                    (TierConfig.max_spend == None) | (TierConfig.max_spend >= annual_spend)
                )
                .order_by(TierConfig.sort_order.desc())
                .first())
        if not tier:
            tier = TierConfig.query.order_by(TierConfig.sort_order).first()
        return tier

    @staticmethod
    def get_tier_config(tier_name):
        return TierConfig.query.filter_by(name=tier_name).first()

    @staticmethod
    def get_all_tiers():
        return TierConfig.query.order_by(TierConfig.sort_order).all()

    @staticmethod
    def recalculate_user_tier(user_id):
        user = User.query.get(user_id)
        if not user:
            return None
        annual_spend = TierService.get_annual_spend(user_id)
        new_tier_config = TierService.get_tier_for_spend(annual_spend)
        if not new_tier_config:
            return None
        old_tier = user.current_tier
        new_tier = new_tier_config.name
        if new_tier != old_tier:
            user.current_tier = new_tier
            db.session.commit()
            old_order = TierService._tier_order(old_tier)
            new_order = TierService._tier_order(new_tier)
            if new_order > old_order:
                from app.services.notification_service import NotificationService
                NotificationService.notify_tier_upgrade(user_id, old_tier, new_tier)
        return new_tier_config

    @staticmethod
    def get_tier_progress(user_id):
        annual_spend = TierService.get_annual_spend(user_id)
        current_tier = TierService.get_tier_for_spend(annual_spend)
        if not current_tier:
            return {}
        all_tiers = TierService.get_all_tiers()
        next_tier = next(
            (t for t in all_tiers if t.sort_order == current_tier.sort_order + 1),
            None
        )
        if not next_tier:
            return {
                'current_tier': current_tier.name,
                'current_spend': annual_spend,
                'next_tier': None,
                'next_threshold': None,
                'spend_remaining': 0,
                'progress_pct': 100,
            }
        tier_range = next_tier.min_spend - current_tier.min_spend
        progress_pct = min(100, int((annual_spend - current_tier.min_spend) / tier_range * 100)) if tier_range > 0 else 100
        return {
            'current_tier': current_tier.name,
            'current_spend': annual_spend,
            'next_tier': next_tier.name,
            'next_threshold': next_tier.min_spend,
            'spend_remaining': max(0, next_tier.min_spend - annual_spend),
            'progress_pct': progress_pct,
        }

    @staticmethod
    def _tier_order(tier_name):
        tier = TierConfig.query.filter_by(name=tier_name).first()
        return tier.sort_order if tier else 0
