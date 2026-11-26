# Database Design

Source of truth: `backend/db/init.sql`.

Relationships: events → alerts → incidents (via `incident_alerts`) → responses.
Assets (`devices`) carry `criticality` used by the risk engine and `is_allowlisted` used by response safety.
Digital twin tables: `network_devices`, `links`, `routes`, `configurations`.
`audit_logs` records every automated and manual action.
