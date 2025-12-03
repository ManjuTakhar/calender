## Calendar Service (FastAPI)

The Calendar Service is a lightweight backend async API for creating, listing, and managing calendar events. It is designed as a minimal event-storage service that could back a personal calendar app, team scheduler, reminder system, or booking solution. 

### This repository demonstrates

- **Building REST APIs with FastAPI**
- **Managing structured data with SQLAlchemy**
- **Using Pydantic for schema validation**
- **Persisting events in a SQLite database**
- **Organizing code into a clean, scalable service layout**

### 🛠️ Tech stack & dependencies

| **Component** | **Purpose**                                |
|--------------|---------------------------------------------|
| FastAPI      | Web framework for building async-first APIs |
| Uvicorn      | ASGI server to run the FastAPI app          |
| SQLAlchemy   | ORM for the persistence layer                |
| SQLite       | Lightweight local database (default)        |
| Pydantic     | Data validation and serialization           |
| Python 3.10+ | Runtime environment                         |

Additional libraries referenced but not yet configured:

- Alembic – planned for database migrations
- `fastapi.middleware.cors` – future CORS support for web clients
- pytest – planned testing framework

### Why this project exists

This project was created as a starter calendar backend that developers can:

- Extend with recurrence rules, reminders, sharing, and permissions
- Use to practice API and DB-layer refactoring
- Apply as an onboarding exercise or template and adapt it to their needs

### Features

- **Event management**
  - `POST /events` – create an event
  - `GET /events` – list all events
  - `GET /events/{id}` – fetch a single event by ID
  - `PUT /events/{id}` – update an event
  - `DELETE /events/{id}` – delete an event
- **Health check**
  - `GET /health`

### Data model

Each event has:

- **id**: integer primary key
- **title**: short summary of the event
- **description**: optional details
- **start_time**: start `datetime`
- **end_time**: end `datetime`
- **is_all_day**: boolean flag

### Project structure

- `app/main.py` – FastAPI app, router wiring, dev entrypoint
- `app/database.py` – SQLAlchemy engine and session setup (hard-coded SQLite)
- `app/models.py` – SQLAlchemy models
- `app/schemas.py` – Pydantic schemas
- `app/crud.py` – basic CRUD helpers
- `app/routes/events.py` – API routes for events

### Quickstart

1. **Clone the repo** and create a virtual env:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure the database** (optional):

   By default the service uses a local SQLite file at `./calendar_dev.db`.

   To override this, set the `CALENDAR_DATABASE_URL` env var.

4. **Run the app**:

   ```bash
   uvicorn main:app --reload
   ```

5. Open the interactive docs at:

   - Swagger UI: `http://localhost:8000/docs`
   - ReDoc: `http://localhost:8000/redoc`

### Future enhancements

- **Validation**
  - Add explicit checks for time-related business rules such as `start_time < end_time`.
- **Updates**
  - Support richer update flows for all editable event fields.
- **Database**
  - We want to move to postgres db.
- **Database configuration**
  - Expand configuration options (for example, using environment variables for the DB URL).
- **Async DB access**
  - Explore async-friendly database integrations.
- **Migrations**
  - Introduce Alembic-based migrations for schema evolution.
- **CORS**
  - Add CORS configuration to make it easier to plug in browser-based frontends.

### Pagination roadmap

We plan to introduce pagination to `GET /events` using query parameters
such as `page` and `page_size` (or `limit`/`offset`) and to include response
metadata like total counts and navigation links.

### Testing

This project is designed to be testable with **pytest** and HTTP client libraries such as `httpx`.

Recommended structure:

- `tests/` – root folder for all tests
  - `tests/unit/` – unit tests for schemas, utility functions, and small pieces of logic
  - `tests/integration/` – API tests hitting the FastAPI app (e.g. via `TestClient` or `httpx`)

Typical coverage:

- CRUD flows for events (create, list, get by id, update, delete)
- validation of time ranges
- pagination behavior when it is introduced

Example commands (once tests are in place):

```bash
pytest
pytest -q --maxfail=1
```

### Linting & formatting

To keep the codebase consistent, a typical setup would include:

- **Black** for code formatting
- **isort** for import ordering
- **Flake8** or **ruff** for linting
- **mypy** (optional) for static type checking

Suggested commands:

```bash
black app
isort app
flake8 app
```

These tools can be wired into pre-commit hooks or the CI pipeline so that every change is automatically checked.

### CI/CD pipeline (outline)

A simple CI/CD pipeline (GitLab) for this service could:

1. **Run on each push / pull request**
   - Install dependencies.
   - Run formatters and linters.
   - Run the test suite.
2. **Build and publish artifacts**
   - Build a Docker image of the FastAPI service.
   - Push the image to a container registry.
3. **Deploy to different environments (staging, pre_prod, prod)**
   - Deploy all `test/*` branches to a staging environment.
   - Deploy all `feature/*` branches to a pre_prod environment.
   - Deploy the `main` branch to the prod environment.
