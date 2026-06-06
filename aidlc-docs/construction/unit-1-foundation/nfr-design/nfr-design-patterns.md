# NFR Design Patterns — Unit 1: Foundation
# PremiumCard Financial Services — Loyalty & Rewards Program

---

## Pattern 1: Application Factory

**Addresses**: MAINT-01, REL-01, REL-02

```python
# app/__init__.py
def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)
    csrf.init_app(app)

    with app.app_context():
        db.create_all()
        SeedService.seed_database()

    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(customer_bp)
    app.register_blueprint(admin_bp, url_prefix='/admin')
    app.register_blueprint(api_bp, url_prefix='/api')

    return app
```

---

## Pattern 2: Flask-Login Integration

**Addresses**: SEC-08, BR-AUTH-05

- `login_manager.user_loader` loads User from DB on every request using session user_id
- `@login_required` decorator on all protected routes
- Custom `@require_role(role)` decorator wraps `@login_required` and adds role check
- `current_user` proxy available in all templates automatically

```python
# Role decorator pattern
def require_role(role):
    def decorator(f):
        @wraps(f)
        @login_required
        def decorated(*args, **kwargs):
            if current_user.role != role:
                abort(403)
            return f(*args, **kwargs)
        return decorated
    return decorator
```

---

## Pattern 3: Secure Session Configuration

**Addresses**: SEC-02, SEC-08

```python
# config.py
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Lax'
PERMANENT_SESSION_LIFETIME = timedelta(minutes=30)
```

---

## Pattern 4: Brute-Force Protection

**Addresses**: SEC-04, BR-AUTH-03

- User model carries `failed_login_attempts` (Integer, default=0) and `locked_until` (DateTime, nullable)
- AuthService.authenticate_user() checks `locked_until > utcnow` before attempting password verify
- On failed attempt: increment counter; if >= 5, set `locked_until = utcnow + 15min`
- On successful login: reset `failed_login_attempts = 0`, `locked_until = None`

---

## Pattern 5: Global Error Handler

**Addresses**: Fail-safe defaults, user-facing error messages

```python
@app.errorhandler(403)
def forbidden(e):
    return render_template('errors/403.html'), 403

@app.errorhandler(404)
def not_found(e):
    return render_template('errors/404.html'), 404

@app.errorhandler(500)
def server_error(e):
    app.logger.error(f"Server error: {e}")
    return render_template('errors/500.html'), 500
```

---

## Pattern 6: CSRF Protection

**Addresses**: SEC-03

- Flask-WTF `CSRFProtect` initialized in `create_app()`
- All POST forms include `{{ form.hidden_tag() }}` or `<input type="hidden" name="csrf_token" value="{{ csrf_token() }}">`
- CSRF validation failure returns 400 with user-friendly error page

---

## Pattern 7: Structured Logging

**Addresses**: SEC-07, MAINT-02

```python
import logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(name)s: %(message)s'
)
```

- No passwords, tokens, or PII in log messages
- Auth events logged at INFO level: "User {user_id} logged in", "Failed login attempt for {email_hash}"
- Errors logged at ERROR level with exception info
