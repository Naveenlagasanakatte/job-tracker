# Job Tracker

A small FastAPI backend for a job-tracking application.

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/)

## Run locally

From the `backend` directory, install the locked dependencies and start the development server:

```powershell
uv sync
uv run fastapi dev main.py --host 127.0.0.1 --port 8000
```

The API is available at <http://127.0.0.1:8000>. Interactive API documentation is at <http://127.0.0.1:8000/docs>.

## Endpoints

| Method | Path | Description |
| --- | --- | --- |
| GET | `/` | Welcome message |
| GET | `/health` | Health check |

## Project layout

```text
backend/
  app/main.py   FastAPI application and endpoints
  main.py       ASGI entry point
main.py         Workspace-level ASGI entry point
```
