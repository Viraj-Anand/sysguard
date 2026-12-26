import pytest

from sysguard.checks import evaluate_load, evaluate_memory


@pytest.mark.parametrize("total,available", [
    ("1000", 500), (1000, "500"), (True, 1), (1000, False), ("a", "b"), (None, 5),
])
def test_memory_non_numeric_is_unknown(total, available):
    finding = evaluate_memory({"MemTotal": total, "MemAvailable": available})
    assert finding.severity == "unknown"


@pytest.mark.parametrize("cpu", ["4", True, False, None, [4]])
def test_load_non_numeric_cpu_count_is_unknown(cpu):
    finding = evaluate_load({"one": 1.0}, cpu)
    assert finding.severity == "unknown"


def test_valid_numeric_inputs_still_work():
    assert evaluate_memory({"MemTotal": 1000, "MemAvailable": 500}).severity == "ok"
    assert evaluate_load({"one": 1.0}, 4).severity == "ok"
