import os
import uuid
from typing import Dict

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
os.makedirs(BASE_DIR, exist_ok=True)

_MEETINGS: Dict[str, Dict] = {}


def generate_id() -> str:
    return uuid.uuid4().hex


def save_audio(meeting_id: str, data: bytes):
    path = os.path.join(BASE_DIR, f"{meeting_id}.audio")
    with open(path, "wb") as f:
        f.write(data)


def save_meeting(meeting_id: str, payload: Dict):
    _MEETINGS[meeting_id] = payload


def list_meetings():
    return [{"id": k, **v} for k, v in _MEETINGS.items()]


def get_meeting(meeting_id: str):
    return _MEETINGS.get(meeting_id)
