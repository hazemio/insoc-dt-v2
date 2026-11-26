# Development Plan

| Phase | Goal | Main owner |
|---|---|---|
| 1 | Topology, VLANs, routing, firewall, connectivity tests | Network |
| 2 | Deploy Suricata & Zeek, collect/validate logs | Security |
| 3 | FastAPI backend, PostgreSQL schema, event APIs | Software |
| 4 | Rules, normalization, correlation, alerting | Security + Software |
| 5 | Dataset, train/evaluate/integrate ML model | ML |
| 6 | Risk scoring + automated response with rollback | ML + Software |
| 7 | Digital twin + simulation/impact analysis | Network + Software |
| 8 | Dashboard, integration, end-to-end tests | Everyone |

Create one GitHub Milestone per phase (`phase-1` … `phase-8` labels exist via `scripts/setup_labels.sh`).
