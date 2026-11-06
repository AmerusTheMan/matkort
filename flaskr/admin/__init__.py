from .places.routes import places
from .tags.routes import tags
from .users.routes import users
from flask import Blueprint

admin = Blueprint("admin", __name__, url_prefix="/admin")

admin.register_blueprint(places)
admin.register_blueprint(tags)
admin.register_blueprint(users)
