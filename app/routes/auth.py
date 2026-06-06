from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import current_user

from app.services.auth_service import AuthService

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('customer.dashboard'))
    if request.method == 'POST':
        user, error = AuthService.register_user(
            email=request.form.get('email', ''),
            password=request.form.get('password', ''),
            first_name=request.form.get('first_name', ''),
            last_name=request.form.get('last_name', ''),
        )
        if error:
            flash(error, 'danger')
            return render_template('auth/register.html',
                                   form_data=request.form)
        confirm = request.form.get('confirm_password', '')
        if request.form.get('password', '') != confirm:
            flash('Passwords do not match.', 'danger')
            return render_template('auth/register.html', form_data=request.form)
        flash(f'Welcome to PremiumCard Rewards, {user.first_name}!', 'success')
        return redirect(url_for('customer.dashboard'))
    return render_template('auth/register.html', form_data={})


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        if current_user.is_admin:
            return redirect(url_for('admin.dashboard'))
        return redirect(url_for('customer.dashboard'))
    if request.method == 'POST':
        user, error = AuthService.authenticate_user(
            email=request.form.get('email', ''),
            password=request.form.get('password', ''),
        )
        if error:
            flash(error, 'danger')
            return render_template('auth/login.html')
        if user.is_admin:
            return redirect(url_for('admin.dashboard'))
        return redirect(url_for('customer.dashboard'))
    return render_template('auth/login.html')


@auth_bp.route('/logout')
def logout():
    AuthService.logout_user_session()
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))


@auth_bp.route('/password-reset', methods=['GET', 'POST'])
def password_reset_request():
    token = None
    if request.method == 'POST':
        email = request.form.get('email', '')
        token = AuthService.generate_reset_token(email)
    return render_template('auth/password_reset_request.html', token=token)


@auth_bp.route('/password-reset/<token>', methods=['GET', 'POST'])
def password_reset(token):
    user = AuthService.validate_reset_token(token)
    if not user:
        flash('Invalid or expired reset link. Please request a new one.', 'danger')
        return redirect(url_for('auth.password_reset_request'))
    if request.method == 'POST':
        new_password = request.form.get('password', '')
        confirm = request.form.get('confirm_password', '')
        if new_password != confirm:
            flash('Passwords do not match.', 'danger')
            return render_template('auth/password_reset.html', token=token)
        success, error = AuthService.reset_password(user, new_password)
        if not success:
            flash(error, 'danger')
            return render_template('auth/password_reset.html', token=token)
        flash('Password updated successfully. Please log in.', 'success')
        return redirect(url_for('auth.login'))
    return render_template('auth/password_reset.html', token=token)
