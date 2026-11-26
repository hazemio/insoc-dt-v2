"""Response actions (skeleton). Every action must be reversible and audited."""
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone


@dataclass
class ResponseResult:
    action: str
    target: str
    status: str
    expires_at: datetime | None = None


def block_ip(ip: str, allowlist: set[str], duration_minutes: int = 30) -> ResponseResult:
    if ip in allowlist:
        return ResponseResult("block_ip", ip, "refused_allowlisted")
    # TODO(phase-6): call pfSense API / Ansible to add the rule
    expires = datetime.now(timezone.utc) + timedelta(minutes=duration_minutes)
    return ResponseResult("block_ip", ip, "pending", expires)


def rollback_block(ip: str) -> ResponseResult:
    # TODO(phase-6): remove the rule and verify
    return ResponseResult("rollback_block", ip, "pending")
