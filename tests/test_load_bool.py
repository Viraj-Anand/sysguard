from sysguard.checks import evaluate_load

def test_load_rejects_bool():
    assert evaluate_load({"one": 0, "five": True, "fifteen": 0}, 4).severity == "unknown"
