# Backend (FastAPI)

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload     # http://localhost:8000/docs
pytest
```

Structure:
- `app/api/routes/` — one file per resource (events, alerts, incidents, firewall, hosts, network, digital_twin, dashboard)
- `app/services/` — business logic (risk engine, correlation, response) — keep routes thin
- `app/core/` — config, security (JWT, hashing)
- `db/init.sql` — PostgreSQL schema (loaded automatically by docker compose)

Most endpoints are **stubs** — implement them phase by phase (see `docs/development-plan.md`).
