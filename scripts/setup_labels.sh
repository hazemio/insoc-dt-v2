#!/usr/bin/env bash
# Requires GitHub CLI: gh auth login
set -e
mk() { gh label create "$1" --color "$2" --description "$3" --force; }
mk network    1d76db "Network engineering"
mk sensors    d93f0b "Suricata / Zeek / Wazuh"
mk ml         5319e7 "Machine learning"
mk backend    0e8a16 "FastAPI / DB"
mk frontend   fbca04 "React dashboard"
mk automation c5def5 "Ansible / response"
mk digital-twin 006b75 "Digital twin"
mk docs       0075ca "Documentation"
mk task       ededed "Planned work"
mk blocked    b60205 "Blocked by something"
mk "phase-1"  bfd4f2 "Network lab"
mk "phase-2"  bfd4f2 "Sensors"
mk "phase-3"  bfd4f2 "Backend"
mk "phase-4"  bfd4f2 "Detection & correlation"
mk "phase-5"  bfd4f2 "ML"
mk "phase-6"  bfd4f2 "Risk & response"
mk "phase-7"  bfd4f2 "Digital twin"
mk "phase-8"  bfd4f2 "Dashboard & integration"
