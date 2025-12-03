from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class EventBase(BaseModel):
    title: str = Field(..., max_length=255)
    description: Optional[str] = None
    start_time: datetime
    end_time: datetime
    is_all_day: bool = False


class EventCreate(EventBase):
    pass


class EventUpdate(BaseModel):
    # NOTE: Ideally this would allow partial updates for all fields.
    # For now we only use `title` in the route logic.
    title: Optional[str] = None
    description: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    is_all_day: Optional[bool] = None


class EventInDBBase(EventBase):
    id: int

    class Config:
        orm_mode = True


class Event(EventInDBBase):
    pass


class EventList(BaseModel):
    # NOTE: Pagination support should eventually add page/size/total fields.
    # TODO: Add basic pagination metadata.
    items: list[Event]


