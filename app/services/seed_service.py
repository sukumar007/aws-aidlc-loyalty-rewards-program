import json
import logging
from datetime import date, timedelta
import random

from app.extensions import db, bcrypt
from app.models.user import User
from app.models.category import Category
from app.models.tier_config import TierConfig
from app.models.catalog_item import CatalogItem
from app.models.transaction import Transaction

logger = logging.getLogger(__name__)

CATEGORIES = [
    ('Dining', 3.0),
    ('Travel', 3.0),
    ('Groceries', 2.0),
    ('Gas', 2.0),
    ('Shopping', 1.5),
    ('Entertainment', 2.0),
    ('Healthcare', 1.0),
]

TIERS = [
    ('Bronze',   0,      4999.99,  1, ['1x points on all purchases', 'Access to rewards catalog', 'Monthly statements']),
    ('Silver',   5000,   14999.99, 2, ['1.25x base points multiplier', 'Priority customer service', 'Travel insurance']),
    ('Gold',     15000,  29999.99, 3, ['1.5x base points multiplier', 'Airport lounge access (2/year)', 'Concierge service']),
    ('Platinum', 30000,  None,     4, ['2x base points multiplier', 'Unlimited lounge access', 'Dedicated relationship manager', 'Annual travel credit $500']),
]

CATALOG_ITEMS = [
    ('$25 Statement Credit',    'Redeem points for a $25 credit on your next statement.',          'Cashback', 2500),
    ('$50 Statement Credit',    'Redeem points for a $50 credit on your next statement.',          'Cashback', 5000),
    ('$100 Statement Credit',   'Redeem points for a $100 credit on your next statement.',         'Cashback', 10000),
    ('$200 Statement Credit',   'Redeem points for a $200 credit on your next statement.',         'Cashback', 20000),
    ('$500 Statement Credit',   'Redeem points for a $500 credit on your next statement.',         'Cashback', 50000),
    ('Economy Flight Voucher',  '$200 off any economy class flight booking.',                      'Travel',   15000),
    ('Business Flight Upgrade', 'Upgrade one economy ticket to business class.',                   'Travel',   30000),
    ('Hotel Night — Standard',  'One complimentary night at a partner hotel (standard room).',     'Travel',   20000),
    ('Hotel Night — Premium',   'One complimentary night at a partner hotel (premium room).',      'Travel',   40000),
    ('Airport Lounge Day Pass', 'Single-day access to 1,300+ airport lounges worldwide.',          'Travel',   8000),
    ('Travel Insurance Bundle', 'Comprehensive travel insurance for one trip up to 14 days.',      'Travel',   12000),
]

SAMPLE_CUSTOMERS = [
    ('Emma',  'Johnson', 'emma.johnson@example.com',   35000),  # Platinum
    ('Liam',  'Smith',   'liam.smith@example.com',     18000),  # Gold
    ('Sofia', 'Garcia',  'sofia.garcia@example.com',   7500),   # Silver
    ('Noah',  'Brown',   'noah.brown@example.com',     2000),   # Bronze
    ('Mia',   'Davis',   'mia.davis@example.com',      500),    # Bronze (new)
]

MERCHANTS = {
    'Dining':        ['The Capital Grille', 'Nobu', 'Cheesecake Factory', 'Local Bistro', 'Sushi Palace'],
    'Travel':        ['Delta Airlines', 'United Airlines', 'Marriott Hotels', 'Hilton', 'Airbnb'],
    'Groceries':     ['Whole Foods', 'Trader Joes', 'Kroger', 'Safeway', 'Costco'],
    'Gas':           ['Shell', 'BP', 'Chevron', 'ExxonMobil', 'Sunoco'],
    'Shopping':      ['Amazon', 'Nordstrom', 'Target', 'Best Buy', 'Apple Store'],
    'Entertainment': ['Netflix', 'Spotify', 'AMC Theaters', 'Broadway Tickets', 'Concert Hall'],
    'Healthcare':    ['CVS Pharmacy', 'Walgreens', 'City Medical Center', 'Dental Care Plus'],
}


class SeedService:

    @staticmethod
    def is_seeded():
        return User.query.first() is not None

    @staticmethod
    def seed_database():
        if SeedService.is_seeded():
            return

        logger.info('Seeding database...')

        # Tier configs
        for name, min_s, max_s, order, benefits in TIERS:
            tier = TierConfig(name=name, min_spend=min_s, max_spend=max_s,
                              sort_order=order, benefits_json=json.dumps(benefits))
            db.session.add(tier)

        # Categories
        cat_map = {}
        for cat_name, multiplier in CATEGORIES:
            cat = Category(name=cat_name, multiplier=multiplier)
            db.session.add(cat)
            cat_map[cat_name] = cat

        # Admin
        admin = User(
            email='admin@premiumcard.com',
            password_hash=bcrypt.generate_password_hash('Admin1234!').decode('utf-8'),
            first_name='Admin',
            last_name='User',
            role='admin',
        )
        db.session.add(admin)

        # Catalog items
        for name, desc, cat, cost in CATALOG_ITEMS:
            db.session.add(CatalogItem(name=name, description=desc, category=cat, points_cost=cost))

        db.session.flush()

        # Sample customers + transactions
        today = date.today()
        year_start = date(today.year, 1, 1)

        for first, last, email, target_spend in SAMPLE_CUSTOMERS:
            user = User(
                email=email,
                password_hash=bcrypt.generate_password_hash('Customer1!').decode('utf-8'),
                first_name=first,
                last_name=last,
                role='customer',
            )
            db.session.add(user)
            db.session.flush()

            if target_spend < 1000:
                num_txns = random.randint(3, 8)
            else:
                num_txns = random.randint(12, 20)

            total_spend = 0
            total_points = 0
            cat_names = list(cat_map.keys())

            for i in range(num_txns):
                cat_name = random.choice(cat_names)
                cat_obj = cat_map[cat_name]
                merchants = MERCHANTS[cat_name]
                merchant = random.choice(merchants)

                if target_spend > 0 and i < num_txns - 1:
                    amount = round(random.uniform(20, target_spend / num_txns * 1.5), 2)
                else:
                    amount = round(random.uniform(10, 150), 2)

                points = int(amount * cat_obj.multiplier)
                days_offset = random.randint(0, (today - year_start).days)
                txn_date = year_start + timedelta(days=days_offset)

                txn = Transaction(
                    user_id=user.id,
                    merchant=merchant,
                    amount=amount,
                    category_id=cat_obj.id,
                    points_earned=points,
                    date=txn_date,
                )
                db.session.add(txn)
                total_spend += amount
                total_points += points

            user.points_balance = total_points
            db.session.flush()

        db.session.commit()

        # Recalculate tiers after commit so annual spend queries work
        from app.services.tier_service import TierService
        customers = User.query.filter_by(role='customer').all()
        for customer in customers:
            TierService.recalculate_user_tier(customer.id)

        logger.info('Database seeding complete.')
