from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_events_empty():
    assert client.get("/api/events").json() == []


def test_dashboard_stats():
    assert "events_total" in client.get("/api/dashboard/statistics").json()
