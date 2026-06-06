from flask import Blueprint, render_template, redirect, url_for, flash, request
from datetime import date
from app.services.auth_service import require_role
from app.services.admin_service import AdminService
from app.services.transaction_service import TransactionService
from app.services.notification_service import NotificationService
from app.models.catalog_item import CatalogItem
from app.models.category import Category

admin_bp = Blueprint('admin', __name__)


@admin_bp.route('/dashboard')
@require_role('admin')
def dashboard():
    overview = AdminService.get_program_overview()
    return render_template('admin/dashboard.html', overview=overview)


@admin_bp.route('/customers')
@require_role('admin')
def customers():
    search = request.args.get('search', '').strip()
    page = request.args.get('page', 1, type=int)
    pagination = AdminService.get_all_customers(search=search or None, page=page)
    return render_template('admin/customers.html', pagination=pagination, search=search)


@admin_bp.route('/customers/<int:user_id>')
@require_role('admin')
def customer_profile(user_id):
    profile = AdminService.get_customer_profile(user_id)
    if not profile:
        flash('Customer not found.', 'danger')
        return redirect(url_for('admin.customers'))
    return render_template('admin/customer_profile.html', profile=profile,
                           categories=Category.query.order_by(Category.name).all(),
                           today=date.today().isoformat())


@admin_bp.route('/customers/<int:user_id>/transactions', methods=['POST'])
@require_role('admin')
def add_customer_transaction(user_id):
    profile = AdminService.get_customer_profile(user_id)
    if not profile:
        flash('Customer not found.', 'danger')
        return redirect(url_for('admin.customers'))
    txn, error = TransactionService.add_transaction(
        user_id=user_id,
        merchant=request.form.get('merchant', ''),
        amount=request.form.get('amount', 0),
        category_id=request.form.get('category_id', type=int),
        txn_date=request.form.get('date', ''),
    )
    if error:
        flash(error, 'danger')
    else:
        flash(f'Transaction added for {profile["user"].full_name}. +{txn.points_earned:,} pts', 'success')
    return redirect(url_for('admin.customer_profile', user_id=user_id))


@admin_bp.route('/catalog')
@require_role('admin')
def catalog():
    status_filter = request.args.get('status', 'all')
    items = AdminService.get_categories()  # reuse for categories
    all_items = CatalogItem.query
    if status_filter == 'active':
        all_items = all_items.filter_by(is_active=True)
    elif status_filter == 'inactive':
        all_items = all_items.filter_by(is_active=False)
    all_items = all_items.order_by(CatalogItem.category, CatalogItem.points_cost).all()
    return render_template('admin/catalog.html', items=all_items, status_filter=status_filter)


@admin_bp.route('/catalog/add', methods=['GET', 'POST'])
@require_role('admin')
def catalog_add():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        description = request.form.get('description', '').strip()
        category = request.form.get('category', '')
        points_cost = request.form.get('points_cost', 0)
        if not name or not description or not category or not points_cost:
            flash('All fields are required.', 'danger')
            return render_template('admin/catalog_form.html', item=None, form_data=request.form)
        try:
            points_cost = int(points_cost)
            if points_cost <= 0:
                raise ValueError
        except ValueError:
            flash('Points cost must be a positive integer.', 'danger')
            return render_template('admin/catalog_form.html', item=None, form_data=request.form)
        AdminService.add_catalog_item(name, description, category, points_cost)
        flash(f'Catalog item "{name}" added.', 'success')
        return redirect(url_for('admin.catalog'))
    return render_template('admin/catalog_form.html', item=None, form_data={})


@admin_bp.route('/catalog/<int:item_id>/edit', methods=['GET', 'POST'])
@require_role('admin')
def catalog_edit(item_id):
    item = CatalogItem.query.get_or_404(item_id)
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        description = request.form.get('description', '').strip()
        category = request.form.get('category', '')
        points_cost = request.form.get('points_cost', 0)
        if not name or not description or not category or not points_cost:
            flash('All fields are required.', 'danger')
            return render_template('admin/catalog_form.html', item=item, form_data=request.form)
        try:
            points_cost = int(points_cost)
            if points_cost <= 0:
                raise ValueError
        except ValueError:
            flash('Points cost must be a positive integer.', 'danger')
            return render_template('admin/catalog_form.html', item=item, form_data=request.form)
        AdminService.update_catalog_item(item_id, name, description, category, points_cost)
        flash(f'Catalog item "{name}" updated.', 'success')
        return redirect(url_for('admin.catalog'))
    return render_template('admin/catalog_form.html', item=item, form_data={})


@admin_bp.route('/catalog/<int:item_id>/toggle', methods=['POST'])
@require_role('admin')
def catalog_toggle(item_id):
    item = AdminService.toggle_catalog_item(item_id)
    if item:
        status = 'activated' if item.is_active else 'deactivated'
        flash(f'"{item.name}" has been {status}.', 'success')
    return redirect(url_for('admin.catalog'))


@admin_bp.route('/categories')
@require_role('admin')
def categories():
    cats = AdminService.get_categories()
    return render_template('admin/categories.html', categories=cats)


@admin_bp.route('/categories/<int:category_id>/update', methods=['POST'])
@require_role('admin')
def update_category(category_id):
    multiplier = request.form.get('multiplier')
    cat, error = AdminService.update_category_multiplier(category_id, multiplier)
    if error:
        flash(error, 'danger')
    else:
        flash(f'{cat.name} multiplier updated to {cat.multiplier}x.', 'success')
    return redirect(url_for('admin.categories'))


@admin_bp.route('/notifications')
@require_role('admin')
def notifications():
    log = NotificationService.get_all_notifications_log()
    search = request.args.get('search', '').strip()
    if search:
        log = [n for n in log if search.lower() in n.user.email.lower()
               or search.lower() in n.user.full_name.lower()]
    return render_template('admin/notifications.html', notifications=log, search=search)
