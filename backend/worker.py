import json
from services.asr import transcribe
from services.summarizer import summarize
from db import update_meeting


def process_meeting(meeting_id: int, audio_path: str):
    try:
        update_meeting(meeting_id, status="processing")
        transcript = transcribe(audio_path)
        result = summarize(transcript)
        update_meeting(
            meeting_id,
            status="done",
            transcript=transcript,
            summary=result["summary"],
            key_decisions=json.dumps(result["key_decisions"]),
            action_items=json.dumps(result["action_items"]),
        )
    except Exception as e:
        update_meeting(meeting_id, status="failed", error=str(e))
