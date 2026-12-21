from flask import *
from repositories import tags

tags_bp = Blueprint("tags", __name__, url_prefix="/tags")

@tags_bp.route("all")
def all():
    found_tags = tags.by_name_search("")
    found_tags = [{"id": tag.id, "name": tag.name} for tag in found_tags]

    return jsonify(found_tags)
