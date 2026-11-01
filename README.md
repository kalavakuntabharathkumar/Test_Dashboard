# Test Result Traceability and Quality Dashboard

Flask dashboard for importing pytest JUnit XML, mapping test IDs to requirement IDs, and displaying traceability and trend data.

## Run locally
Python 3.10+. `python -m venv .venv`; activate; `pip install -r requirements.txt`; `python scripts/init_db.py`; `python -m pytest`; `python run.py`. Uses SQLite by default. Set `DATABASE_URL=postgresql://postgres:postgres@localhost:5432/traceability` for PostgreSQL.

Postgres: `docker compose up -d db`, then export `DATABASE_URL=postgresql://postgres:postgres@localhost:5432/traceability`. Upload JUnit XML via dashboard or run `python scripts/import_sample.py`.

## JUnit XML format
The importer reads testcase nodes and maps IDs via `tests/traceability.csv` (test ID, requirement ID). Unmapped tests appear as Unmapped. CSV export is available; PDF-ready print view via browser print.
