from flask import Blueprint, render_template


users_bp = Blueprint("users", __name__, url_prefix="/users", template_folder="templates")


@users_bp.route("/")
def index():
    return render_template("index.html")
