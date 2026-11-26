from pydantic import BaseModel
from fastapi import APIRouter

router = APIRouter(prefix="/hosts", tags=["hosts"])


class QuarantineRequest(BaseModel):
    host_ip: str
    reason: str = ""


@router.post("/quarantine")
def quarantine(req: QuarantineRequest) -> dict:
    # TODO(phase-6): move host to Quarantine VLAN 50 via automation
    return {"host_ip": req.host_ip, "status": "not_implemented"}
