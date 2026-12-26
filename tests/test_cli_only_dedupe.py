import json

from sysguard.cli import run


class Reader:
    def meminfo(self):
        return "MemTotal: 1000 kB\nMemAvailable: 150 kB\n"

    def loadavg(self):
        return "1.00 1.00 1.00 1/10 1\n"

    def cpu_count(self):
        return 4

    def disk_usage(self, path):
        return 10.0


def test_only_dedupes_repeated_checks_preserving_order(capsys):
    run(["--format", "json", "--fail-on", "none", "--only", "memory,disk,memory"], reader=Reader())
    findings = json.loads(capsys.readouterr().out)["findings"]
    assert [f["check"] for f in findings] == ["memory", "disk"]


def test_only_duplicate_memory_runs_check_once(capsys):
    class CountingReader(Reader):
        calls = 0

        def meminfo(self):
            type(self).calls += 1
            return super().meminfo()

    run(["--format", "json", "--fail-on", "none", "--only", "memory,memory"], reader=CountingReader())
    findings = json.loads(capsys.readouterr().out)["findings"]
    assert [f["check"] for f in findings] == ["memory"]
    assert CountingReader.calls == 1
