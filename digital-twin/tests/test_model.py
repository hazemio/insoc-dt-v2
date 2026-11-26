import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "model", Path(__file__).resolve().parents[1] / "src" / "model.py"
)
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)


def test_router_failure_impact():
    t = model.Topology()
    for a, b in [("PC", "R1"), ("R1", "Core"), ("Core", "Server")]:
        t.add_link(a, b)
    assert t.impact_of_failure("R1", [("PC", "Server")]) == [("PC", "Server")]


def test_redundant_path_survives():
    t = model.Topology()
    for a, b in [("A", "R1"), ("A", "R2"), ("R1", "B"), ("R2", "B")]:
        t.add_link(a, b)
    assert t.impact_of_failure("R1", [("A", "B")]) == []
