from fastapi import APIRouter, File, UploadFile, BackgroundTasks
from ..services import asr, llm, storage
from ..models import MeetingCreate
from datetime import datetime

router = APIRouter()


@router.post("/upload")
async def upload_audio(file: UploadFile = File(...), background_tasks: BackgroundTasks = None):
    """Accepts an audio file, stores it, transcribes, and generates summary asynchronously."""
    contents = await file.read()
    meeting = {
        "id": storage.generate_id(),
        "filename": file.filename,
        "uploaded_at": datetime.utcnow().isoformat(),
    }
    storage.save_audio(meeting["id"], contents)

    def process():
        transcript = asr.transcribe_bytes(contents)
        summary = llm.summarize_transcript(transcript)
        storage.save_meeting(meeting["id"], {"transcript": transcript, "summary": summary})

    if background_tasks:
        background_tasks.add_task(process)
    else:
        process()

    return {"meeting_id": meeting["id"], "status": "processing"}
