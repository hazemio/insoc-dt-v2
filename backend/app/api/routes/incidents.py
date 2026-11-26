from fastapi import APIRouter

router = APIRouter(prefix="/incidents", tags=["incidents"])


@router.get("")
def list_incidents() -> list:
    # TODO(phase-6)
    return []


@router.post("/{incident_id}/respond")
def respond(incident_id: int, action: str = "block") -> dict:
    # TODO(phase-6): policy check -> automation -> audit log -> verify
    return {"incident_id": incident_id, "action": action, "status": "not_implemented"}
