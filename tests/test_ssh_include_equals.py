"""sshd accepts `Include=path` and `Include = path`; both must be expanded."""

import pytest

from sysguard.checks import check_reader_ssh
from sysguard.host import HostReader


@pytest.mark.parametrize("line", [
    "Include sshd_config.d/*.conf",
    "Include=sshd_config.d/*.conf",
    "Include = sshd_config.d/*.conf",
    "Include =sshd_config.d/*.conf",
    "Include= sshd_config.d/*.conf",
    "include=sshd_config.d/*.conf",
])
def test_include_forms_expand_dropin(tmp_path, line):
    dropins = tmp_path / "sshd_config.d"
    dropins.mkdir()
    (dropins / "10-root.conf").write_text("PermitRootLogin yes\n")
    main = tmp_path / "sshd_config"
    main.write_text(f"{line}\n")

    segments, readable = HostReader(ssh_path=main).ssh_config_segments()

    assert readable
    assert [s for s in segments if "reason" in s] == []
    assert any("PermitRootLogin yes" in s.get("text", "") for s in segments)
    findings = check_reader_ssh(HostReader(ssh_path=main))[0]
    assert any("PermitRootLogin" in f.message for f in findings), findings


def test_equals_include_without_pattern_is_reported(tmp_path):
    main = tmp_path / "sshd_config"
    main.write_text("Include=\n")

    findings = check_reader_ssh(HostReader(ssh_path=main))[0]

    assert [f.detail["reason"] for f in findings] == ["no-pattern"]
