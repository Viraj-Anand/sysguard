from pathlib import Path

from sysguard.checks import check_reader_ssh
from sysguard.host import HostReader


def test_single_quoted_include_is_expanded(tmp_path: Path) -> None:
    d = tmp_path / "my conf.d"
    d.mkdir()
    (d / "a.conf").write_text("PermitRootLogin yes\n", encoding="utf-8")
    main = tmp_path / "sshd_config"
    main.write_text(f"Include '{d.as_posix()}/*.conf'\n", encoding="utf-8")
    findings = check_reader_ssh(HostReader(ssh_path=main))[0]
    assert any(f.severity != "ok" for f in findings)
