from flask import Flask
from .db import db
from .bcrypt import bcrypt
from .app_secrets import flask_session_key
from .admin import admin_bp
from .main.routes import main_bp
from .api import api_bp


def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///data.db"
    app.secret_key = app_secrets.flask_session_key
    
    db.init_app(app)
    bcrypt.init_app(app)

    # Create databse if it does not already exist.
    with app.app_context():
        db.create_all()
        app.register_blueprint(admin_bp)
        app.register_blueprint(main_bp)
        app.register_blueprint(api_bp)

        




    return app

