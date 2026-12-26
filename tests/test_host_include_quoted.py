from pathlib import Path

from sysguard.checks import check_reader_ssh
from sysguard.host import HostReader


def test_quoted_include_is_expanded(tmp_path: Path) -> None:
    inc = tmp_path / "inc.conf"
    inc.write_text("PermitRootLogin yes\n", encoding="utf-8")
    main = tmp_path / "sshd_config"
    main.write_text(f'Include "{inc.as_posix()}"\n', encoding="utf-8")
    findings = check_reader_ssh(HostReader(ssh_path=main))[0]
    assert any(f.severity != "ok" for f in findings)
