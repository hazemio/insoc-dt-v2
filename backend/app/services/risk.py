"""Risk engine.

Risk Score = f(attack severity, confidence, frequency, target asset criticality).
All inputs are normalized to 0..1. Weights are a starting point: tune and justify
them in the final report.

Policy (from the project document):
    0-30   Low       -> log
    31-60  Medium    -> alert
    61-80  High      -> alert + controlled temporary block
    81-100 Critical  -> automated response according to policy
"""

WEIGHTS = {"severity": 0.35, "confidence": 0.25, "frequency": 0.15, "criticality": 0.25}


def _clamp(x: float) -> float:
    return max(0.0, min(1.0, x))


def risk_score(severity: float, confidence: float, frequency: float, criticality: float) -> int:
    value = (
        WEIGHTS["severity"] * _clamp(severity)
        + WEIGHTS["confidence"] * _clamp(confidence)
        + WEIGHTS["frequency"] * _clamp(frequency)
        + WEIGHTS["criticality"] * _clamp(criticality)
    )
    return round(value * 100)


def risk_level(score: int) -> str:
    if score <= 30:
        return "low"
    if score <= 60:
        return "medium"
    if score <= 80:
        return "high"
    return "critical"


POLICY_ACTION = {
    "low": "log",
    "medium": "alert",
    "high": "alert_and_temporary_block",
    "critical": "automated_response",
}
