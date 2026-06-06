import logging
from config import config
from app.extensions import db, login_manager, bcrypt, csrf
from flask import Flask

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(name)s: %(message)s',
)


def create_app(config_name='default'):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config[config_name])

    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)
    csrf.init_app(app)

    from app.models import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    from app.routes.auth import auth_bp
    from app.routes.customer import customer_bp
    from app.routes.admin import admin_bp
    from app.routes.api import api_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(customer_bp)
    app.register_blueprint(admin_bp, url_prefix='/admin')
    app.register_blueprint(api_bp, url_prefix='/api')

    @app.errorhandler(403)
    def forbidden(e):
        return app.jinja_env.get_template('errors/403.html').render(), 403

    @app.errorhandler(404)
    def not_found(e):
        return app.jinja_env.get_template('errors/404.html').render(), 404

    @app.errorhandler(500)
    def server_error(e):
        app.logger.error('Server error: %s', e)
        return app.jinja_env.get_template('errors/500.html').render(), 500

    with app.app_context():
        db.create_all()
        from app.services.seed_service import SeedService
        SeedService.seed_database()

    return app
