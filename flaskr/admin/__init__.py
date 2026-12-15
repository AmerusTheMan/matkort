from .places import places_bp
from .tags import tags_bp
from .users import users_bp
from flask import Blueprint

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

admin_bp.register_blueprint(places_bp)
admin_bp.register_blueprint(tags_bp)
admin_bp.register_blueprint(users_bp)
