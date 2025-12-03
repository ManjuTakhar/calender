from typing import Iterable, Optional

from sqlalchemy.orm import Session

from . import models, schemas


def create_event(db: Session, event_in: schemas.EventCreate) -> models.Event:
    db_event = models.Event(
        title=event_in.title,
        description=event_in.description,
        start_time=event_in.start_time,
        end_time=event_in.end_time,
        is_all_day=event_in.is_all_day,
    )
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event


def get_events(db: Session) -> Iterable[models.Event]:
    return db.query(models.Event).order_by(models.Event.start_time.asc()).all()


def get_event(db: Session, event_id: int) -> Optional[models.Event]:
    return db.query(models.Event).filter(models.Event.id == event_id).first()


def update_event_title_only(
    db: Session, db_event: models.Event, event_in: schemas.EventUpdate
) -> models.Event:
    
    if event_in.title is not None:
        db_event.title = event_in.title

    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event


def delete_event(db: Session, db_event: models.Event) -> None:
    db.delete(db_event)
    db.commit()


