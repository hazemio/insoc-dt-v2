from pydantic import BaseModel
from fastapi import APIRouter

router = APIRouter(prefix="/digital-twin", tags=["digital-twin"])


class SimulationRequest(BaseModel):
    scenario: str  # e.g. router_failure | link_down | ospf_change | acl_change | port_scan
    params: dict = {}


@router.post("/simulate")
def simulate(req: SimulationRequest) -> dict:
    # TODO(phase-7): call digital-twin engine, return impact analysis
    return {"scenario": req.scenario, "status": "not_implemented"}


@router.post("/validate")
def validate(config: dict) -> dict:
    # TODO(phase-7): validate proposed config change before applying
    return {"valid": None, "status": "not_implemented"}
