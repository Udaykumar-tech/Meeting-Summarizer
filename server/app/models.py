from pydantic import BaseModel
from typing import List, Optional


class ActionItem(BaseModel):
    who: Optional[str]
    what: str
    due: Optional[str]


class MeetingCreate(BaseModel):
    filename: str


class Meeting(BaseModel):
    id: str
    transcript: str
    summary: str
    decisions: List[str] = []
    action_items: List[ActionItem] = []
