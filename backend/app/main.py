from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import (
    alerts,
    dashboard,
    digital_twin,
    events,
    firewall,
    health,
    hosts,
    incidents,
    network,
)

app = FastAPI(title="INSOC-DT API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
for module in (events, alerts, incidents, firewall, hosts, network, digital_twin, dashboard):
    app.include_router(module.router, prefix="/api")
