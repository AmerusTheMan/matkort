from flask import *
from repositories import places

places_bp = Blueprint("places", __name__, url_prefix="/places", template_folder="templates")

def parse_place_form():

    name = request.form.get("name", "")
    address = request.form.get("address")
    map_link = request.form.get("map_link", "")
    travel_time_min = request.form.get("travel_time_min", type=int)
    extra_info = request.form.get("extra_info")
    tags = request.form.getlist("tags", type=int)


    if len(name) < 3: flash("Name must be at least 3 characters")
    if type(address) != str: flash("Invalid address")
    if not map_link.startswith("https://"): flash("Map link must begin with 'https://'")
    if type(extra_info) != str: flash("Invalid extra info")
    if type(travel_time_min) != int: flash("Travel time must be whole number")


    return {
        "name": name,
        "address": address,
        "map_link": map_link,
        "travel_time_min": travel_time_min,
        "extra_info": extra_info,
        "tags": tags,
        "accepted": not bool(session.get("_flashes", []))
    }

    



@places_bp.route("/", methods=["GET"])
def index():
    return render_template("places/index.html", places=places.all())


@places_bp.route("/create", methods=["GET"])
def create():
    return render_template("places/create.html", place=places.empty())


@places_bp.route("<int:id>", methods=["GET"])
def show(id):
    return render_template("places/show.html", place=places.by_id(id))


@places_bp.route("<int:id>/edit", methods=["GET"])
def edit(id):
    return render_template("places/edit.html", place=places.by_id(id))




@places_bp.route("/", methods=["POST"])
def new():
    data = parse_place_form()

    #extra check, can not be used in parse_data as that will stop updates from passing the same name
    if places.by_name(data["name"]):
        flash("Name is already in use")
        data["accepted"] = False

    if data["accepted"]:
        created_place = places.add(
            name=data["name"],
            address=data["address"],
            map_link=data["map_link"],
            travel_time_min=data["travel_time_min"],
            extra_info=data["extra_info"],
            tag_ids=data["tags"]
        )
    else:
        return redirect(url_for(request.blueprint+".create"))

    return redirect(url_for(request.blueprint+".show", id=created_place.id))


@places_bp.route("<int:id>/update", methods=["POST"])
def update(id):
    data = parse_place_form()
    
    if data["accepted"]:
        updated_place = places.update(
            place_id=id,
            name=data["name"],
            address=data["address"],
            map_link=data["map_link"],
            travel_time_min=data["travel_time_min"],
            extra_info=data["extra_info"],
            tag_ids=data["tags"]
        )
    else:
        return redirect(url_for(request.blueprint+".edit", id=id))

    return redirect(url_for(request.blueprint+".show", id=updated_place.id))


@places_bp.route("<int:id>/delete", methods=["POST"])
def delete(id):
    return redirect(url_for(request.blueprint+".index", id=id))