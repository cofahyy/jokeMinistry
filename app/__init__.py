from flask import Flask
from flask_migrate import Migrate
from flask_login import LoginManager
from app.extensions import db

from logging_config import configure_logging

from flask_cors import CORS

login_manager = LoginManager()
migrate = Migrate()


def create_app(config=None):
    app = Flask(__name__)

    CORS(app, origins=["http://localhost:5173"])

    app.config['SECRET_KEY'] = 'dev-secret-key'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///moj.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    if config:
        app.config.update(config)

    db.init_app(app)
    configure_logging(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)

    from app.routes.auth import auth_bp
    from app.routes.jokes import jokes_bp
    from app.routes.ratings import ratings_bp
    from app.routes.api_v1 import api_v1_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(jokes_bp)
    app.register_blueprint(ratings_bp)
    app.register_blueprint(api_v1_bp)

    return app


@login_manager.user_loader
def load_user(user_id):
    from app.models import User
    return User.query.get(int(user_id))
