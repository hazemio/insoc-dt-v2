# API & Event Schema

Interactive docs: `/docs` (Swagger) when the backend runs.

| Method | Path | Purpose |
|---|---|---|
| POST | /api/events | Ingest normalized event |
| GET | /api/events | List events |
| GET | /api/alerts | List alerts |
| GET | /api/incidents | List incidents |
| POST | /api/incidents/{id}/respond | Trigger response |
| POST | /api/firewall/block | Block IP (temporary) |
| POST | /api/hosts/quarantine | Move host to quarantine VLAN |
| GET | /api/network/topology | Topology from the twin |
| POST | /api/digital-twin/simulate | Run what-if / security simulation |
| POST | /api/digital-twin/validate | Validate proposed config |
| GET | /api/dashboard/statistics | Dashboard counters |

## Normalized event (shared contract: sensors → backend)
```json
{
  "timestamp": "2026-01-01T12:00:00Z",
  "source": "suricata",
  "event_type": "port_scan",
  "src_ip": "10.10.20.50",
  "dst_ip": "10.10.30.10",
  "src_port": 44444,
  "dst_port": 22,
  "protocol": "tcp",
  "severity": 3,
  "raw": {}
}
```
