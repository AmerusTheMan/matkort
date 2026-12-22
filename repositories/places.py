from flaskr.db import db, Place, Tag
from sqlalchemy import Select



def add(name: str, address: str, map_link: str, travel_time_min: int, extra_info: str, tag_ids: list[int]) -> Place:

    # replace tag-id for coresponding tag
    tags = db.session.scalars(
        db.select(Tag).where(Tag.id.in_(tag_ids))
    ).all()


    #create place object
    place = Place(
        name = name,
        address = address,
        map_link = map_link,
        travel_time_min = travel_time_min,
        extra_info = extra_info,
        tags = tags
    )

    db.session.add(place)

    db.session.commit()

    return place

def update(place_id: int, name: str, address: str, map_link: str, travel_time_min: int, extra_info: str, tag_ids: list[int]) -> Place:
    tags = db.session.scalars(
        db.select(Tag).where(Tag.id.in_(tag_ids))
    ).all()
    place = by_id(place_id)
    
    #place.name = name,
    place.address = address
    place.map_link = map_link
    place.travel_time_min = travel_time_min
    place.extra_info = extra_info
    place.tags = tags

    db.session.commit()

    return place

def empty():
    return Place(
        name = "",
        address = "",
        map_link = "",
        travel_time_min = "",
        extra_info = "",
        tags = []
    )

def delete(place: int) -> None:
    place = by_id(place)
    
    db.session.delete(place)


def by_id(id: int) -> Place:
    place = db.get_or_404(Place, id, description="Place not found")
    return place


def by_name(place_name: str) -> Place:
    command = db.select(Place).where(Place.name == place_name)
    place = db.session.scalars(command).one_or_none()
    
    return place


def by_name_search(query: str) -> list[Place]:
    command = db.select(Place).where(Place.name.like(f"%{query}%"))
    places = db.session.scalars(command).all()

    return places

def by_tags(*tag_ids: list[int]):
    command = db.select(Place).where(
        *[
            Place.tags.any(Tag.id == tag_id)
            for tag_id in tag_ids
        ]
    )

    places = db.session.scalars(command).all()

    return places

def all():
    places = db.session.scalars(
        db.select(Place)
    ).all()

    return places


def commit_changes():
    db.session.commit()