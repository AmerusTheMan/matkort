from flaskr.db import db, Tag


def add(name: str) -> Tag:
    tag = Tag(name = name)
    db.session.add(tag)

    return tag


def update(tag_id: int, name: str) -> Tag:
    tag = by_id(tag_id)
    
    tag.name = name

    db.session.commit()

    return tag


def delete(tag: int) -> None:
    tag = by_id(tag)
    db.session.delete(tag)

def all():
    tags = db.session.scalars(
        db.select(Tag)
    ).all()

    return tags

def empty():
    return Tag(
        name=""
    )

def by_id(id: int) -> Tag:
    tag = db.get_or_404(Tag, id, description="Tag not found")
    return tag


def by_name(tag_name: str) -> Tag:
    command = db.select(Tag).where(Tag.name == tag_name)
    tag = db.session.scalars(command).one_or_none()
    return tag

def by_name_search(query: str) -> list[Tag]:
    command = db.select(Tag).where(Tag.name.like(f"%{query}%"))
    tags = db.session.scalars(command).all()
    return tags




