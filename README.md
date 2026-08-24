# Meeting Summarizer

Transcribes meeting audio and generates action-oriented summaries: transcript + summary + key decisions + action items, entirely locally (no cloud API costs).

## Architecture

```
React frontend  --->  FastAPI backend  --->  faster-whisper (local ASR)
  (upload/view)          |                --->  Ollama (local LLM, JSON output)
                          v
                       SQLite (meetings.db)
```

Flow: user uploads audio → backend saves file, creates a `pending` row, spawns a background thread → thread transcribes with faster-whisper → sends transcript to a local Ollama model with a JSON-structured prompt → stores summary/key decisions/action items → frontend polls and renders the result once `status = done`.

## Tech stack

- Backend: FastAPI, faster-whisper (ASR), Ollama (LLM), SQLite
- Frontend: React + Vite
- No cloud accounts or paid APIs required

## Quickstart

1. [Backend setup](backend/README.md)
2. [Frontend setup](frontend/README.md)

## Demo Video

See [demo/DEMO_SCRIPT.md](demo/DEMO_SCRIPT.md) for the walkthrough script. Video shows: upload audio → status transitions from pending to done → transcript, summary, key decisions, and action items rendered in the UI.

Link: _TODO — add recorded video link here_
