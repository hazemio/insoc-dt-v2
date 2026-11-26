# INSOC-DT — Intelligent Network Security Operations Center with Digital Twin

> Graduation project: networking + IDS + SIEM + machine learning + automated incident response + network digital twin.

![CI](https://github.com/OWNER/INSOC-DT/actions/workflows/ci.yml/badge.svg)

## What is it?
A platform that moves from *Detect → Alert → Manual action* to
**Monitor → Detect → Analyze → Correlate → Risk Score → Decide → Respond → Verify**,
plus a **digital twin** of the lab network for what-if analysis and security simulation.

## Repository layout
| Folder | Content | Owner role |
|---|---|---|
| `network/` | EVE-NG/GNS3 topologies, Cisco configs, IP/VLAN plan | Network Engineer |
| `sensors/` | Suricata rules, Zeek scripts, Wazuh config | Security Engineer |
| `ml/` | Dataset prep, feature engineering, training, evaluation | AI/ML Engineer |
| `backend/` | FastAPI, PostgreSQL schema, correlation, risk, incidents | Software/SOC Engineer |
| `frontend/` | React + Tailwind SOC dashboard | Software/SOC Engineer |
| `automation/` | Ansible playbooks, firewall/quarantine response scripts | Software/SOC Engineer |
| `digital-twin/` | Topology model, simulation & impact analysis | Network + Software |
| `docs/` | Architecture, API, DB design, plan, demo flow, ADRs | Everyone |

## Quick start (development)
```bash
git clone https://github.com/OWNER/INSOC-DT.git && cd INSOC-DT
make up          # copies .env.example -> .env, starts db + backend + frontend
```
- Backend API docs: http://localhost:8000/docs
- Dashboard: http://localhost:5173

Run tests: `make test` (backend and ml need their `requirements-dev.txt` installed).

## Documentation
Start with [`docs/architecture.md`](docs/architecture.md), then [`docs/development-plan.md`](docs/development-plan.md).
Team workflow: [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Safety & ethics
All attack traffic is generated **only inside the isolated lab** (Kali VM on its own VLAN/network). Never run it against third-party networks. See [`SECURITY.md`](SECURITY.md).

## Team
| Role | Member |
|---|---|
| Network Engineer | _TBD_ |
| Security Engineer | _TBD_ |
| AI/ML & Security | _TBD_ |
| Software/SOC Engineer | _TBD_ |

## License
MIT — see [`LICENSE`](LICENSE).
