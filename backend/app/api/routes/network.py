from fastapi import APIRouter

router = APIRouter(prefix="/network", tags=["network"])


@router.get("/topology")
def topology() -> dict:
    # TODO(phase-7): return nodes/links from the digital twin model
    return {"nodes": [], "links": []}
