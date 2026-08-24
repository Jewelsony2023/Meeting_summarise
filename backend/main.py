import os
import shutil
import uuid
import json
import threading

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from db import init_db, create_meeting, get_meeting, list_meetings
from worker import process_meeting

app = FastAPI(title="Meeting Summarizer")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "storage/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.on_event("startup")
def startup():
    init_db()


def _to_dict(row):
    result = dict(row)
    result["key_decisions"] = json.loads(result["key_decisions"]) if result["key_decisions"] else []
    result["action_items"] = json.loads(result["action_items"]) if result["action_items"] else []
    return result


@app.post("/meetings")
async def upload_meeting(file: UploadFile = File(...)):
    ext = os.path.splitext(file.filename)[1] or ".wav"
    saved_name = f"{uuid.uuid4().hex}{ext}"
    dest_path = os.path.join(UPLOAD_DIR, saved_name)
    with open(dest_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    meeting_id = create_meeting(filename=file.filename)
    threading.Thread(target=process_meeting, args=(meeting_id, dest_path), daemon=True).start()
    return {"id": meeting_id, "status": "pending"}


@app.get("/meetings")
def get_meetings():
    return [_to_dict(row) for row in list_meetings()]


@app.get("/meetings/{meeting_id}")
def get_meeting_detail(meeting_id: int):
    row = get_meeting(meeting_id)
    if not row:
        raise HTTPException(404, "Meeting not found")
    return _to_dict(row)
