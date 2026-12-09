# FastAPI Boilerplate

A clean, modular, production-ready FastAPI boilerplate with Pydantic v2 settings, structured routing, health checks, and pytest setup.

## Features
- **FastAPI** with automatic OpenAPI/Swagger docs (`/docs`)
- **Pydantic Settings** for environment configuration (`.env`)
- **Modular Structure** (`api/v1`, `core`, `models`, `schemas`, `services`)
- **CORS Middleware** configured
- **Docker & Docker Compose** support
- **Pytest** test suite ready

## Quickstart

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure environment variables:
   ```bash
   cp .env.example .env
   ```

4. Run the development server:
   ```bash
   uvicorn app.main:app --reload
   ```

5. Visit `http://127.0.0.1:8000/docs` for interactive API documentation.
