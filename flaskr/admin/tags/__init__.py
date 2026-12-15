from flask import Blueprint, render_template


tags_bp = Blueprint("tags", __name__, url_prefix="/tags", template_folder="templates")


@tags_bp.route("/")
def index():
    return render_template("index.html")
