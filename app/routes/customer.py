from flask import Blueprint, render_template, redirect, url_for, flash, request
from datetime import date
from flask_login import login_required, current_user

from app.services.auth_service import require_role
from app.services.transaction_service import TransactionService
from app.services.tier_service import TierService
from app.services.notification_service import NotificationService
from app.models.category import Category

customer_bp = Blueprint('customer', __name__)


@customer_bp.route('/')
def index():
    if current_user.is_authenticated:
        if current_user.is_admin:
            return redirect(url_for('admin.dashboard'))
        return redirect(url_for('customer.dashboard'))
    return redirect(url_for('auth.login'))


@customer_bp.route('/dashboard')
@require_role('customer')
def dashboard():
    recent_transactions = TransactionService.get_recent_transactions(current_user.id, limit=5)
    tier_progress = TierService.get_tier_progress(current_user.id)
    tier_config = TierService.get_tier_config(current_user.current_tier)
    notifications = NotificationService.get_notifications(current_user.id, limit=5)
    summary = TransactionService.get_transaction_summary(current_user.id)
    return render_template(
        'customer/dashboard.html',
        recent_transactions=recent_transactions,
        tier_progress=tier_progress,
        tier_config=tier_config,
        notifications=notifications,
        summary=summary,
    )


@customer_bp.route('/transactions')
@require_role('customer')
def transactions():
    category_id = request.args.get('category_id', type=int)
    date_range = request.args.get('date_range', 'all')
    page = request.args.get('page', 1, type=int)
    pagination = TransactionService.get_transactions(
        current_user.id, category_id=category_id,
        date_range=date_range, page=page,
    )
    categories = Category.query.order_by(Category.name).all()
    return render_template(
        'customer/transactions.html',
        pagination=pagination,
        categories=categories,
        selected_category=category_id,
        selected_range=date_range,
    )


@customer_bp.route('/transactions/add', methods=['GET', 'POST'])
@require_role('customer')
def add_transaction():
    categories = Category.query.order_by(Category.name).all()
    if request.method == 'POST':
        txn, error = TransactionService.add_transaction(
            user_id=current_user.id,
            merchant=request.form.get('merchant', ''),
            amount=request.form.get('amount', 0),
            category_id=request.form.get('category_id', type=int),
            txn_date=request.form.get('date', ''),
        )
        if error:
            flash(error, 'danger')
            return render_template('customer/add_transaction.html',
                                   categories=categories, form_data=request.form,
                                   today=date.today().isoformat())
        flash(f'Transaction added! You earned {txn.points_earned:,} points.', 'success')
        return redirect(url_for('customer.transactions'))
    return render_template('customer/add_transaction.html',
                           categories=categories, form_data={},
                           today=date.today().isoformat())


@customer_bp.route('/tier-benefits')
@require_role('customer')
def tier_benefits():
    tiers = TierService.get_all_tiers()
    return render_template('customer/tier_benefits.html', tiers=tiers)


# Catalog, redemptions, analytics routes added in Units 3 & 4
@customer_bp.route('/catalog')
@require_role('customer')
def catalog():
    from app.services.rewards_service import RewardsService
    category_filter = request.args.get('category', 'All')
    items = RewardsService.get_catalog_items(
        category=None if category_filter == 'All' else category_filter
    )
    return render_template('customer/catalog.html', items=items,
                           selected_category=category_filter,
                           user_points=current_user.points_balance)


@customer_bp.route('/catalog/redeem/<int:item_id>', methods=['POST'])
@require_role('customer')
def redeem(item_id):
    from app.services.rewards_service import RewardsService
    redemption, error = RewardsService.redeem_item(current_user.id, item_id)
    if error:
        flash(error, 'danger')
    else:
        flash(f'Redemption successful! {redemption.points_spent:,} points deducted.', 'success')
    return redirect(url_for('customer.catalog'))


@customer_bp.route('/redemptions')
@require_role('customer')
def redemptions():
    from app.services.rewards_service import RewardsService
    history = RewardsService.get_redemption_history(current_user.id)
    return render_template('customer/redemptions.html', redemptions=history)


@customer_bp.route('/analytics')
@require_role('customer')
def analytics():
    from app.services.analytics_service import AnalyticsService
    date_range = request.args.get('date_range', 'last_12m')
    spending = AnalyticsService.get_spending_by_category(current_user.id, date_range)
    points_history = AnalyticsService.get_points_by_month(current_user.id, date_range)
    redemption_list = AnalyticsService.get_redemption_list(current_user.id)
    return render_template(
        'customer/analytics.html',
        spending=spending,
        points_history=points_history,
        redemption_list=redemption_list,
        selected_range=date_range,
    )
