# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Sistema de Gestión is a Django-based project management web application (Spanish-language UI). It supports projects, tasks, teams, documents, comments, and reporting. The system uses SQLite3 as its database and includes Django Channels for WebSocket support and Celery for background tasks (both configured but minimally used).

## Development Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Apply database migrations
python manage.py migrate

# Run the development server
python manage.py runserver

# Create demo/test data
python manage.py createdata        # Custom management command (10+ demo users)
python crear_datos_prueba.py       # Standalone script with test projects/tasks
python crear_usuario_demo.py       # Creates usuario_demo / demo1234

# Access Django admin
# Navigate to /admin/ after creating a superuser:
python manage.py createsuperuser

# Run tests
python manage.py test projects
```

## Architecture

### Project Layout

- `sistema_gestion/` — Django project config: `settings.py`, `urls.py` (root router), `asgi.py` (WebSocket), `celery.py`
- `projects/` — The only Django app; contains all models, views, forms, admin config, and migrations
- `templates/` — All templates live here (root-level `base.html`, `registration/`, and `projects/` subdirectory)
- `media/` — User-uploaded files, organized as `media/documents/{project_id}/`

### URL Routing (Incomplete)

`sistema_gestion/urls.py` currently only defines two routes:
- `reports/` → `projects_views.reports`
- `reports/download_pdf/` → `projects_views.download_report_pdf`

The dashboard, project CRUD, task management, and document routes are not yet wired up in the URL config, even though templates and forms for them exist.

### Data Models (`projects/models.py`)

Five models with the following key relationships:

- **Team** → M2M with `User` (members)
- **Project** → FK to `User` (owner), FK to `Team`, M2M with `User` (members); statuses: `planning`, `in_progress`, `completed`, `on_hold`
- **Task** → FK to `Project`, FK to `User` (assigned_to); statuses: `todo`, `in_progress`, `review`, `done`; priorities: `low`, `medium`, `high`, `urgent`
- **Comment** → FK to `Task`, FK to `User` (author)
- **Document** → FK to `Project`, FileField (stored under `media/documents/{project_id}/`), auto-detects file type from extension

### Views (`projects/views.py`)

Note: `download_report_pdf` has dead code after its `return response` statement (lines 123–173 are unreachable — a leftover from a WeasyPrint implementation that was replaced with ReportLab).

### Frontend

Templates extend `templates/base.html` which defines a complete CSS design system via custom properties (CSS variables, dark mode via `data-theme="dark"`). Uses Chart.js for visualizations and Font Awesome 6.4.0 for icons. No build step — pure Django template rendering.

### AI Agent

`templates/ai_agent.html` exists as a placeholder for an agentic AI feature. The `.env` has an `OPENAI_API_KEY` variable that is currently unset (`"Sin clave API proporcionada"`).

## Environment Variables

Copy `.env` and set real values:
```
OPENAI_API_KEY="your-key-here"
```

`manage.py`, `asgi.py`, and `wsgi.py` all load `.env` via `python-dotenv`.
