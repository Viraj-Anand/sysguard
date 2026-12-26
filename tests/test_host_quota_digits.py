from sysguard.host import HostReader


def test_quota_rejects_odd_digits():
    for q in ("1_0", "+5", "\u0663"):
        assert HostReader._quota_to_cpus(q, "1") is None
    assert HostReader._quota_to_cpus("200000", "100000") == 2
