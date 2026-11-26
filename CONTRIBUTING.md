# Contributing Guide

## Branching model
- `main` — stable, demo-ready. Protected: PR + 1 review + passing CI.
- `develop` — integration branch. All features merge here first.
- `feature/<area>-<short-name>` — e.g. `feature/backend-incident-api`
- `fix/<area>-<short-name>` — bug fixes
- `docs/<short-name>` — documentation only

Areas: `network`, `sensors`, `ml`, `backend`, `frontend`, `automation`, `twin`, `docs`.

Flow: branch from `develop` → commit → open PR to `develop` → review → squash merge.
Release to `main` happens from `develop` at the end of each phase (tag `v0.x`).

## Commit messages (Conventional Commits)
```
<type>(<scope>): <short summary>
```
Types: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `ci`.
Examples:
- `feat(backend): add POST /api/events endpoint`
- `feat(sensors): add SSH brute force Suricata rule`
- `docs(network): document VLAN addressing plan`

## Pull requests
- Small and focused; link the issue (`Closes #12`).
- Fill in the PR template; CI must pass.
- At least one reviewer from a different area when touching shared interfaces (API, DB schema, event format).

## Shared contracts (change only via PR + discussion)
- Event schema → `docs/api.md`
- Database schema → `backend/db/init.sql` and `docs/database.md`
- IP/VLAN plan → `network/ip-plan.md`

## Code style
- Python: `ruff` (lint + format), type hints, docstrings for public functions.
- JS/React: functional components, Tailwind utilities.
- Never commit datasets, pcaps, VM images, or secrets.

## Issues & labels
Run `scripts/setup_labels.sh` once (needs GitHub CLI `gh`) to create the standard labels.
Use the issue templates: Task, Bug, Feature request. Track progress in a GitHub Project board with columns: Backlog → In Progress → Review → Done.
