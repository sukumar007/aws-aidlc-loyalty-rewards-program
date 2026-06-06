import pytest
from app.services.notification_service import NotificationService
from app.services.auth_service import AuthService
from app.models.notification import Notification


def test_notify_welcome(db):
    user, _ = AuthService.register_user('notif@example.com', 'Password1!', 'N', 'U')
    notifs = NotificationService.get_notifications(user.id)
    assert any(n.type == 'welcome' for n in notifs)


def test_notify_tier_upgrade(db):
    user, _ = AuthService.register_user('tier_notif@example.com', 'Password1!', 'T', 'U')
    NotificationService.notify_tier_upgrade(user.id, 'Bronze', 'Silver')
    notifs = NotificationService.get_notifications(user.id)
    assert any(n.type == 'tier_upgrade' for n in notifs)


def test_notify_milestone(db):
    user, _ = AuthService.register_user('mile@example.com', 'Password1!', 'M', 'U')
    NotificationService.notify_milestone(user.id, 1000)
    notifs = NotificationService.get_notifications(user.id)
    assert any(n.type == 'milestone' for n in notifs)


def test_milestone_deduplication(db):
    user, _ = AuthService.register_user('dedup@example.com', 'Password1!', 'D', 'U')
    NotificationService.notify_milestone(user.id, 1000)
    NotificationService.notify_milestone(user.id, 1000)
    count = Notification.query.filter_by(user_id=user.id, type='milestone').count()
    assert count == 1


def test_notify_redemption(db):
    user, _ = AuthService.register_user('redeem_notif@example.com', 'Password1!', 'R', 'U')
    NotificationService.notify_redemption(user.id, '$25 Statement Credit', 2500)
    notifs = NotificationService.get_notifications(user.id)
    assert any(n.type == 'redemption' for n in notifs)
