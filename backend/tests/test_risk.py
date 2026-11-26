from app.services.risk import risk_level, risk_score


def test_extremes():
    assert risk_score(0, 0, 0, 0) == 0
    assert risk_score(1, 1, 1, 1) == 100


def test_levels():
    assert risk_level(30) == "low"
    assert risk_level(31) == "medium"
    assert risk_level(61) == "high"
    assert risk_level(81) == "critical"


def test_ssh_bruteforce_on_critical_server_is_critical():
    assert risk_level(risk_score(0.9, 0.95, 0.9, 1.0)) == "critical"
