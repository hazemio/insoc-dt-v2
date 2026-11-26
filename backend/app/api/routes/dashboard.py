from fastapi import APIRouter

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/statistics")
def statistics() -> dict:
    # TODO(phase-8): aggregate from DB
    return {
        "events_total": 0,
        "alerts_active": 0,
        "incidents_open": 0,
        "blocked_ips": 0,
        "isolated_hosts": 0,
    }
