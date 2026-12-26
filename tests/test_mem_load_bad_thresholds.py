import pytest

from sysguard.checks import evaluate_load, evaluate_memory

BAD = [float("nan"), float("inf"), float("-inf"), True, False, "high", None]
MEM = {"MemTotal": 1000, "MemAvailable": 500}
LOAD = {"one": 1.0, "five": 1.0, "fifteen": 1.0}


@pytest.mark.parametrize("bad", BAD, ids=repr)
@pytest.mark.parametrize("which", ["warn_below", "critical_below"])
def test_memory_bad_thresholds(bad, which):
    result = evaluate_memory(MEM, **{which: bad})
    assert result.check == "memory"
    assert result.severity == "unknown"
    assert result.message == "invalid memory thresholds"


@pytest.mark.parametrize("bad", BAD, ids=repr)
@pytest.mark.parametrize("which", ["warn_factor", "critical_factor"])
def test_load_bad_thresholds(bad, which):
    result = evaluate_load(LOAD, 2, **{which: bad})
    assert result.check == "load"
    assert result.severity == "unknown"
    assert result.message == "invalid load thresholds"


def test_valid_thresholds_unchanged():
    assert evaluate_memory(MEM).severity == "ok"
    assert evaluate_memory(MEM, 60, 10).severity == "warning"
    assert evaluate_load(LOAD, 2).severity == "ok"
    assert evaluate_load(LOAD, 2, 0.4, 1.0).severity == "warning"
    assert evaluate_memory(MEM, 20, 10).message != "invalid memory thresholds"
