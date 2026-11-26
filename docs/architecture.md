# Architecture

```
Internet → Firewall → User/Server Networks
        → Sensors (Suricata/Zeek) → Event Collector → Detection (Rules + ML)
        → Correlation → Risk Engine → Incident/Response Engine
        → Firewall / Router / Quarantine → SOC Dashboard

Parallel: Network Telemetry → Digital Twin → Simulation/Failure/Security Testing → Impact Analysis → Dashboard
```

Workflow: Monitor → Detect → Analyze → Correlate → Risk Score → Decide → Respond → Verify.

## Components
| Component | Tech | Folder |
|---|---|---|
| Lab network | EVE-NG/GNS3, Cisco IOS, pfSense | `network/` |
| Sensors | Suricata, Zeek, Wazuh | `sensors/` |
| API / engines | FastAPI, PostgreSQL | `backend/` |
| ML | scikit-learn, XGBoost | `ml/` |
| Response | Ansible, Python, REST/SSH | `automation/` |
| Digital twin | Python | `digital-twin/` |
| Dashboard | React, Tailwind | `frontend/` |

## Risk policy
| Score | Level | Action |
|---|---|---|
| 0–30 | Low | log |
| 31–60 | Medium | alert |
| 61–80 | High | alert + controlled temporary block |
| 81–100 | Critical | automated response per policy |

## Response safety
Allowlists, thresholds, expiration, approval for sensitive actions, audit logs, rollback.

## Architecture Decision Records
Put significant decisions in `docs/adr/NNNN-title.md`.
