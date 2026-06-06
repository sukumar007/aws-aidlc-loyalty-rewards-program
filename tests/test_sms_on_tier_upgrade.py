import os
from datetime import date

from app.services.tier_service import TierService
from app.models.user import User
from app.models.transaction import Transaction
from app.models.category import Category
from app.models.tier_config import TierConfig
from app.models.notification import Notification


def test_sms_sent_on_tier_upgrade(app, db):
    # ensure instance dir cleared of sms_log for test isolation
    sms_path = os.path.join(os.getcwd(), 'instance', 'sms_log.txt')
    try:
        if os.path.exists(sms_path):
            os.remove(sms_path)
    except Exception:
        pass

    # Create or get a category
    cat = Category.query.filter_by(name='Shopping').first()
    if not cat:
        cat = Category(name='Shopping', multiplier=1.5)
        db.session.add(cat)

    # Seed tier configs if missing
    tiers = [
        ('Bronze', 0, 4999, 1),
        ('Silver', 5000, 14999, 2),
        ('Gold', 15000, 29999, 3),
        ('Platinum', 30000, None, 4),
    ]
    if TierConfig.query.count() == 0:
        for name, min_s, max_s, order in tiers:
            tc = TierConfig(name=name, min_spend=min_s, max_spend=max_s, sort_order=order, benefits_json='[]')
            db.session.add(tc)

    db.session.commit()

    # Create a test user with phone number
    user = User(
        email='unit_sms_user@example.com',
        first_name='UnitSMS',
        last_name='Tester',
        password_hash='x',
        phone_number='+15559990001',
    )
    db.session.add(user)
    db.session.commit()

    # Add a transaction that forces an upgrade to Silver (6000)
    amount = 6000.0
    tx = Transaction(
        user_id=user.id,
        merchant='Unit Test Purchase',
        amount=amount,
        category_id=cat.id,
        points_earned=int(round(amount * cat.multiplier)),
        date=date.today(),
    )
    db.session.add(tx)
    db.session.commit()

    # Recalculate tier which should trigger notification + SMS
    new_tier = TierService.recalculate_user_tier(user.id)
    assert new_tier is not None
    assert new_tier.name == 'Silver'

    # Check notification record
    notif = Notification.query.filter_by(user_id=user.id, type='tier_upgrade').order_by(Notification.created_at.desc()).first()
    assert notif is not None
    assert notif.sms_sent is True
    assert notif.sms_body is not None
    assert 'upgraded' in notif.sms_body.lower()

    # Check sms_log.txt contents
    assert os.path.exists(sms_path), 'sms_log.txt was not created'
    with open(sms_path, 'r', encoding='utf-8') as fh:
        contents = fh.read()
    assert user.phone_number in contents
    assert str(user.id) in contents
    assert 'upgraded' in contents.lower()
