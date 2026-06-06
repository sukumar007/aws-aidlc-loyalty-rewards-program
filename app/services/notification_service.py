import logging
from app.extensions import db
from app.models.notification import Notification
from app.models.user import User
from app.services.sms_service import SMSService

logger = logging.getLogger(__name__)

MILESTONES = [1000, 5000, 10000, 25000, 50000]


class NotificationService:

    @staticmethod
    def create_notification(user_id, type, message, email_subject, email_body):
        notif = Notification(
            user_id=user_id,
            type=type,
            message=message,
            email_subject=email_subject,
            email_body=email_body,
        )
        db.session.add(notif)
        db.session.commit()
        return notif

    @staticmethod
    def get_notifications(user_id, limit=5):
        return (Notification.query
                .filter_by(user_id=user_id)
                .order_by(Notification.created_at.desc())
                .limit(limit)
                .all())

    @staticmethod
    def get_all_notifications_log():
        return (Notification.query
                .order_by(Notification.created_at.desc())
                .all())

    @staticmethod
    def notify_welcome(user_id):
        user = User.query.get(user_id)
        if not user:
            return
        NotificationService.create_notification(
            user_id=user_id,
            type='welcome',
            message=f'Welcome to PremiumCard Rewards, {user.first_name}! Start earning points on every purchase.',
            email_subject='Welcome to PremiumCard Rewards!',
            email_body=(
                f'Dear {user.first_name},\n\n'
                'Welcome to the PremiumCard Loyalty & Rewards Program!\n\n'
                'You are now enrolled as a Bronze member. Start using your card to earn points '
                'and unlock higher tiers with exclusive benefits.\n\n'
                'The PremiumCard Rewards Team'
            ),
        )

    @staticmethod
    def notify_tier_upgrade(user_id, old_tier, new_tier):
        user = User.query.get(user_id)
        if not user:
            return
        NotificationService.create_notification(
            user_id=user_id,
            type='tier_upgrade',
            message=f"Congratulations! You've been upgraded from {old_tier} to {new_tier} tier.",
            email_subject=f"You've reached {new_tier} status!",
            email_body=(
                f'Dear {user.first_name},\n\n'
                f'Congratulations! Your spending has qualified you for {new_tier} tier status.\n\n'
                f'You now have access to all {new_tier} tier benefits. Log in to view your new perks.\n\n'
                'The PremiumCard Rewards Team'
            ),
        )
        # Attempt to send SMS if user has a phone number configured. Record result in the notification record.
        try:
            sms_sent = False
            if getattr(user, 'phone_number', None):
                sms_sent = SMSService.send_tier_upgrade_sms(user, old_tier, new_tier)
                if sms_sent:
                    # update latest notification entry with sms info (best-effort)
                    latest = Notification.query.filter_by(user_id=user_id, type='tier_upgrade').order_by(Notification.created_at.desc()).first()
                    if latest:
                        latest.sms_body = f"Congrats {user.first_name}! You've been upgraded from {old_tier} to {new_tier} tier."
                        latest.sms_sent = True
                        latest.sms_sent_at = __import__('datetime').datetime.now(__import__('datetime').timezone.utc)
                        db.session.commit()
        except Exception:
            logger.exception('Error sending tier upgrade SMS for user=%s', user_id)
        logger.info('Tier upgrade notification: user=%s %s -> %s', user_id, old_tier, new_tier)

    @staticmethod
    def notify_milestone(user_id, milestone_points):
        # Deduplication: check if milestone already notified
        existing = Notification.query.filter(
            Notification.user_id == user_id,
            Notification.type == 'milestone',
            Notification.message.contains(f'{milestone_points:,} points'),
        ).first()
        if existing:
            return
        user = User.query.get(user_id)
        if not user:
            return
        NotificationService.create_notification(
            user_id=user_id,
            type='milestone',
            message=f"You've earned {milestone_points:,} points! Keep spending to unlock more rewards.",
            email_subject=f'Milestone reached: {milestone_points:,} points!',
            email_body=(
                f'Dear {user.first_name},\n\n'
                f'Amazing! You have reached {milestone_points:,} points in your PremiumCard Rewards account.\n\n'
                'Visit the rewards catalog to redeem your points for cashback, travel, and more.\n\n'
                'The PremiumCard Rewards Team'
            ),
        )

    @staticmethod
    def notify_redemption(user_id, item_name, points_spent):
        user = User.query.get(user_id)
        if not user:
            return
        NotificationService.create_notification(
            user_id=user_id,
            type='redemption',
            message=f'Your redemption of "{item_name}" for {points_spent:,} points has been processed.',
            email_subject=f'Redemption confirmed: {item_name}',
            email_body=(
                f'Dear {user.first_name},\n\n'
                f'Your redemption of "{item_name}" for {points_spent:,} points has been successfully processed.\n\n'
                'Thank you for being a valued PremiumCard member.\n\n'
                'The PremiumCard Rewards Team'
            ),
        )

    @staticmethod
    def check_and_notify_milestones(user_id, points_balance):
        for threshold in MILESTONES:
            if points_balance >= threshold:
                NotificationService.notify_milestone(user_id, threshold)
