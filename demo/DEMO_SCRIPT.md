# Demo Video Script

1. Start Ollama: `ollama serve` (skip if already running as a service).
2. Start backend: `cd backend && uvicorn main:app --reload --port 8000`.
3. Start frontend: `cd frontend && npm run dev`, open http://localhost:5173.
4. Upload a short sample meeting audio clip (1-3 min) via the upload form.
5. Point out the status badge changing: pending → processing → done.
6. Select the meeting and show the rendered summary, key decisions, action items table, and full transcript.
7. (Optional) Upload a corrupt/non-audio file to show the `failed` status + error message.
