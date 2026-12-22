from flask import *
from repositories import tags

tags_bp = Blueprint("tags", __name__, url_prefix="/tags", template_folder="templates")

def parse_tag_form():
    name = request.form.get("name", "")

    if len(name) < 3: flash("Name must be at least 3 characters")
    
    return {
        "name": name,
        "accepted": not bool(session.get("_flashes", []))
    }


@tags_bp.route("/", methods=["GET"])
def index():
    return render_template("tags/index.html", tags=tags.all())


@tags_bp.route("/create", methods=["GET"])
def create():
    return render_template("tags/create.html", tag=tags.empty())


@tags_bp.route("<int:id>", methods=["GET"])
def show(id):
    return render_template("tags/show.html", tag=tags.by_id(id))


@tags_bp.route("<int:id>/edit", methods=["GET"])
def edit(id):
    return render_template("tags/edit.html", tag=tags.by_id(id))




@tags_bp.route("/", methods=["POST"])
def new():
    data = parse_tag_form()

    #extra check, can not be used in parse_data as that will stop updates from passing the same name
    if tags.by_name(data["name"]):
        flash("Name is already in use")
        data["accepted"] = False

    if data["accepted"]:
        created_tag = tags.add(
            name=data["name"],
        )
    else:
        return redirect(url_for(request.blueprint+".create"))

    return redirect(url_for(request.blueprint+".show", id=created_tag.id))


@tags_bp.route("<int:id>/update", methods=["POST"])
def update(id):
    data = parse_tag_form()
    
    if data["accepted"]:
        updated_tag = tags.update(
            tag_id=id,
            name=data["name"],
        )
    else:
        return redirect(url_for(request.blueprint+".edit", id=id))

    return redirect(url_for(request.blueprint+".show", id=updated_tag.id))


@tags_bp.route("<int:id>/delete", methods=["POST"])
def delete(id):
    return redirect(url_for(request.blueprint+".index", id=id))