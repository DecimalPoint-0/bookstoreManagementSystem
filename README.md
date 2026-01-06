# Bookstore Management System — Deployment Guide

This repository contains a FastAPI application. The following notes and files scaffold a production-ready deployment (Docker + Docker Compose), database configuration, and common integrations.

Quick start (local, virtualenv):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt

# Copy .env.example to .env and edit values
copy .env.example .env

# Run development server
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Run with Docker Compose (MySQL + Redis):

```powershell
copy .env.example .env
docker compose up --build
```

Production run (Docker):

```powershell
docker build -t bookstore-app .
docker run -e DATABASE_URL="your-db-url" -p 8000:8000 bookstore-app
```

Notes:
- `app/core/database.py` reads `DATABASE_URL` from environment; default is a local SQLite file for quick dev.
- Alembic is included in `requirements.txt`; run `alembic init` and configure `alembic.ini` to use `DATABASE_URL` for migrations.
- A `worker` service is scaffolded using Celery + Redis; implement `app/worker.py` with a `celery` instance when you add background tasks.
- For production use behind a reverse proxy (NGINX) and manage secrets with a secrets manager or environment variables.

Next steps (recommended):
- Add Alembic `env.py` integration and create initial migration.
- Implement `app/worker.py` and task modules for background jobs.
- Add CI/CD pipeline and health/readiness checks.# Bookstore Management System (FastAPI)

## Features
- SQLite database
- Admin & staff roles
- JWT authentication
- Book inventory
- Sales tracking

## Run Project
pip install -r requirements.txt
uvicorn app.main:app --reload

## Docs
http://127.0.0.1:8000/docs