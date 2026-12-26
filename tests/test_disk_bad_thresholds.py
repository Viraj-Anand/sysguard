import pytest

from sysguard.checks import evaluate_disk


@pytest.mark.parametrize("warn,crit", [
    (float("nan"), 95.0), (85.0, float("nan")), (float("inf"), 95.0), ("x", 95.0),
])
def test_bad_thresholds_unknown(warn, crit):
    f = evaluate_disk(99.0, warn, crit)
    assert f.severity == "unknown"
    assert f.message == "invalid disk thresholds"


def test_defaults_unchanged():
    assert evaluate_disk(99.0).severity == "critical"
    assert evaluate_disk(90.0).severity == "warning"
    assert evaluate_disk(10.0).severity == "ok"
