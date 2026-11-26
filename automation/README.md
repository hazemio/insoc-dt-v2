# Automation & Response

- `ansible/` — playbooks to configure devices / apply and roll back firewall rules
- `response/` — Python response actions called by the backend

Safety requirements for every action: allowlist check, expiry, audit log, rollback, verification step.
