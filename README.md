# TDD FastAPI SQLModel Todo API

A small Todo API built with FastAPI, SQLModel, MySQL, and a test-driven development workflow. The repository is
organised as a working application plus step-by-step implementation guides.

## Documentation

- [Build the Todo API with TDD](docs/tdd-fastapi.md) — project setup, database configuration, models, schemas,
  repositories, routes, testing, and quality checks. Its database setup describes the earlier PostgreSQL configuration;
  use the MySQL instructions below.
- [Redis-backed sessions with TDD](docs/redis-session.md) — a test-first plan for secure, server-side Redis sessions.

## Requirements

- Python 3.14 or later
- [uv](https://docs.astral.sh/uv/)
- MySQL and Redis for sessions

The test suite uses in-memory SQLite and an in-memory session store.

## Quick start

Install the locked project dependencies:

```bash
uv sync
```

## MySQL setup

Start a MySQL server and create the database using a MySQL administrator account:

```sql
CREATE DATABASE todo_db CHARACTER SET utf8mb4;
```

Create or use a MySQL application account with access to `todo_db`. Set its password in your current shell without
adding it to a file:

```bash
printf "MySQL password: "
read -r -s MYSQL_PASSWORD
printf "\n"
export MYSQL_PASSWORD
```

Copy `.env.example` to `.env` and replace its values with your local connection details. For example:

```dotenv
MYSQL_USER=todo_app
MYSQL_DB=todo_db
DATABASE_URL=mysql+pymysql://${MYSQL_USER}:${MYSQL_PASSWORD}@127.0.0.1:3306/${MYSQL_DB}
LOG_LEVEL=INFO
REDIS_URL=redis://localhost:6379/0
SESSION_SECRET=replace-with-a-long-random-secret
```

PyMySQL is installed with the project dependencies. URL-encode special characters in the username and password before
putting them in the connection URL. The application creates tables at startup, but the database must already exist.
Keep `.env` and secrets out of version control. Environment variables already set in your shell take precedence over
`.env` values.

## Run the API

```bash
uv run uvicorn app.main:app --reload
```

The API is served at `http://127.0.0.1:8000`. Check it with:

```bash
curl http://127.0.0.1:8000/health
```

Interactive OpenAPI documentation is available at `http://127.0.0.1:8000/docs` while the server is running.

## Test and quality commands

```bash
uv run pytest
make test
make test-unit
make test-integration
make lint
make format
```

`make test` runs the unit and integration suites. The detailed TDD guide explains the tests and implementation sequence.

## API overview

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/health` | Service health check |
| `POST` | `/todos` | Create a todo |
| `GET` | `/todos` | List todos |
| `GET` | `/todos/{todo_id}` | Get one todo |
| `PATCH` | `/todos/{todo_id}` | Update a todo |
| `DELETE` | `/todos/{todo_id}` | Delete a todo |

Redis-backed sessions are enabled in the application. See the
[Redis session guide](docs/redis-session.md) for details.
