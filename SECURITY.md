# Security Policy

## Lab-only rule
Attack scenarios (port scan, SSH brute force, traffic spike, ARP spoofing) are executed **only** in the isolated lab environment. Do not point any tool at networks you do not own.

## Secrets
- Never commit `.env`, keys, passwords, or tokens. Use `.env.example` for templates.
- If a secret is committed by mistake, rotate it immediately and tell the team.

## Automated response safety
Response actions must respect: allowlists, thresholds, expiration, approval for sensitive actions, audit logs, and rollback.

## Reporting a vulnerability
Open a private message to the team lead (do not open a public issue for security bugs).
