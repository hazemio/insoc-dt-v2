from datetime import datetime

from pydantic import BaseModel
from fastapi import APIRouter

router = APIRouter(prefix="/events", tags=["events"])


class EventIn(BaseModel):
    """Normalized event from Suricata/Zeek/Wazuh. Keep in sync with docs/api.md."""

    timestamp: datetime
    source: str  # suricata | zeek | wazuh
    event_type: str
    src_ip: str | None = None
    dst_ip: str | None = None
    src_port: int | None = None
    dst_port: int | None = None
    protocol: str | None = None
    severity: int = 1
    raw: dict = {}


@router.post("", status_code=202)
def ingest_event(event: EventIn) -> dict:
    # TODO(phase-3): persist to PostgreSQL, then trigger detection pipeline
    return {"accepted": True}


@router.get("")
def list_events() -> list:
    # TODO(phase-3): query DB with filters/pagination
    return []
