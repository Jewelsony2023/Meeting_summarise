# Frontend — Meeting Summarizer

React (Vite) app to upload meeting audio and view transcript + summary + action items.

## Prerequisites

- Node 18+

## Setup

```bash
cd frontend
npm install
```

## Running

```bash
npm run dev
```

Opens at http://localhost:5173

## Backend URL

By default the frontend talks to `http://localhost:8000`. To point at a different backend, create a `.env` file in `frontend/`:

```
VITE_API_URL=http://localhost:8000
```
