# Backend — Meeting Summarizer

FastAPI service: accepts audio upload, transcribes locally with faster-whisper, summarizes locally with Ollama, stores everything in SQLite.

## Prerequisites

- Python 3.10+
- ffmpeg on PATH (needed for non-WAV audio formats)
  - Windows: `choco install ffmpeg` or download from https://ffmpeg.org/download.html and add the `bin` folder to PATH
- Ollama installed: https://ollama.com/download

## Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

Pull an LLM model for Ollama (one-time):

```bash
ollama pull llama3
```

If your machine has limited RAM, use a lighter model instead:

```bash
ollama pull llama3.2:3b
# or
ollama pull phi3
```

Then set `OLLAMA_MODEL` accordingly (see env vars below).

## Running

Start Ollama (if not already running as a background service):

```bash
ollama serve
```

Start the API:

```bash
uvicorn main:app --reload --port 8000
```

Swagger docs: http://localhost:8000/docs

## Environment variables

| Variable | Default | Description |
|---|---|---|
| `WHISPER_MODEL` | `base` | faster-whisper model size (`tiny`, `base`, `small`, `medium`) |
| `OLLAMA_MODEL` | `llama3` | Ollama model used for summarization |
| `OLLAMA_URL` | `http://localhost:11434/api/generate` | Ollama HTTP endpoint |

## API reference

**Upload audio**
```bash
curl -X POST http://localhost:8000/meetings -F "file=@sample.wav"
```

**List meetings**
```bash
curl http://localhost:8000/meetings
```

**Get meeting detail (poll until status is "done")**
```bash
curl http://localhost:8000/meetings/1
```
