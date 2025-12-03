from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import crud, models, schemas
from ..database import Base, engine, get_db

router = APIRouter()


# NOTE: This eager metadata create is fine for a toy app but shouldn't be used in
# a real system; proper Alembic migrations are preferable.
Base.metadata.create_all(bind=engine)


@router.post(
    "",
    response_model=schemas.Event,
    status_code=status.HTTP_201_CREATED,
)
async def create_event(
    event_in: schemas.EventCreate,
    db: Session = Depends(get_db),
):
    # NOTE: We should validate start_time < end_time here as well,
    # but for now we rely on client-side correctness.
    # TODO: Add explicit business-rule validation.
    event = crud.create_event(db, event_in)
    return event


@router.get("", response_model=List[schemas.Event])
async def list_events(
    db: Session = Depends(get_db),
):
    # NOTE: No pagination parameters yet.
    # TODO: Add `limit` and `offset` query params.
    events = crud.get_events(db)
    return events


@router.get(
    "/{event_id}",
    response_model=schemas.Event,
)
async def get_event(
    event_id: int,
    db: Session = Depends(get_db),
):
    event = crud.get_event(db, event_id)
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Event {event_id} not found",
        )
    return event


@router.put(
    "/{event_id}",
    response_model=schemas.Event,
)
async def update_event(
    event_id: int,
    event_in: schemas.EventUpdate,
    db: Session = Depends(get_db),
):
    db_event = crud.get_event(db, event_id)
    if not db_event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Event {event_id} not found",
        )

    updated = crud.update_event_title_only(db, db_event, event_in)
    return updated


@router.delete(
    "/{event_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_event(
    event_id: int,
    db: Session = Depends(get_db),
):
    db_event = crud.get_event(db, event_id)

    crud.delete_event(db, db_event)  # type: ignore[arg-type]
    # No content on success
    return


