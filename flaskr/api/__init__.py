from flask import *
from .tags import tags_bp

api_bp = Blueprint("bp", __name__, url_prefix="/api")

api_bp.register_blueprint(tags_bp)
