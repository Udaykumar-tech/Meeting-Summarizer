from fastapi import APIRouter, HTTPException
from ..services import storage

router = APIRouter()


@router.get("/")
def list_meetings():
    return storage.list_meetings()


@router.get("/{meeting_id}")
def get_meeting(meeting_id: str):
    data = storage.get_meeting(meeting_id)
    if not data:
        raise HTTPException(status_code=404, detail="Meeting not found")
    return data
