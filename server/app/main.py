from fastapi import FastAPI
from .routers import upload, meetings

app = FastAPI(title="Meeting Summarizer")

app.include_router(upload.router, prefix="", tags=["upload"])
app.include_router(meetings.router, prefix="/meetings", tags=["meetings"])
