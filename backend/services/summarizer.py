import os
import json
import requests

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")

PROMPT_TEMPLATE = """You are an assistant that summarizes meeting transcripts for a project team.

Given the meeting transcript below, do the following:
1. Write a concise summary (3-6 sentences) of what was discussed.
2. List the key decisions that were made during the meeting.
3. List the action items. Each action item must have: a clear task description, the owner if mentioned (otherwise "Unassigned"), and a due date if mentioned (otherwise "Not specified").

Return ONLY valid JSON with this exact structure and no other text:
{{
  "summary": "<string>",
  "key_decisions": ["<string>", "..."],
  "action_items": [
    {{"task": "<string>", "owner": "<string>", "due_date": "<string>"}}
  ]
}}

Transcript:
\"\"\"
{transcript}
\"\"\"
"""


def summarize(transcript: str) -> dict:
    prompt = PROMPT_TEMPLATE.format(transcript=transcript)
    resp = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "format": "json",
            "stream": False,
        },
        timeout=300,
    )
    resp.raise_for_status()
    raw = resp.json()["response"]
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError:
        # ponytail: naive fallback, upgrade to a repair/retry pass if models drift off schema
        parsed = {"summary": raw, "key_decisions": [], "action_items": []}
    parsed.setdefault("summary", "")
    parsed.setdefault("key_decisions", [])
    parsed.setdefault("action_items", [])
    return parsed
