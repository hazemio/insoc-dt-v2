# Sensors (Suricata / Zeek / Wazuh)

- `suricata/rules/local.rules` — our custom detection rules
- `zeek/` — Zeek scripts and config
- `wazuh/` — Wazuh agent/manager config

Output must be normalized to the event schema in `docs/api.md` and sent to `POST /api/events`.
Test every rule against the lab attacker only, and record detection time + false positives.
