# Todo API application

This package contains the FastAPI Todo API, SQLModel database access, and Redis-backed session handling. The application
uses MySQL through the PyMySQL driver; tests use in-memory SQLite and a session store.

## Setup and MySQL

From the repository root, install dependencies with `uv sync`. Start MySQL and Redis, create a MySQL database and
application account, and configure `DATABASE_URL`, `REDIS_URL`, and `SESSION_SECRET` in the root `.env` file. The MySQL
URL has the form `mysql+pymysql://USER:PASSWORD@127.0.0.1:3306/todo_db`; URL-encode special characters in credentials.
The application creates tables at startup, but the database must exist first.

See the [main README](../README.md#mysql-setup) for setup instructions and an environment example.

## Run and test

Run these commands from the repository root:

```bash
uv run uvicorn app.main:app --reload
uv run pytest
```

The API is available at `http://127.0.0.1:8000` and its local interactive documentation at
`http://127.0.0.1:8000/docs`. The test suite requires `SESSION_SECRET` to be set, for example in the root `.env` file.
