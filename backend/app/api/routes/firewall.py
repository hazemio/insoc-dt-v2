from pydantic import BaseModel
from fastapi import APIRouter

router = APIRouter(prefix="/firewall", tags=["firewall"])


class BlockRequest(BaseModel):
    ip: str
    duration_minutes: int = 30
    reason: str = ""


@router.post("/block")
def block_ip(req: BlockRequest) -> dict:
    # TODO(phase-6): allowlist check, call automation, record Response, schedule expiry
    return {"ip": req.ip, "status": "not_implemented"}
