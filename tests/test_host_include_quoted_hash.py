from pathlib import Path

from sysguard.checks import check_reader_ssh
from sysguard.host import HostReader


def test_hash_inside_quoted_include_is_not_a_comment(tmp_path: Path) -> None:
    sub = tmp_path / "d#1"
    sub.mkdir()
    (sub / "inc.conf").write_text("PermitRootLogin yes\n", encoding="utf-8")
    main = tmp_path / "sshd_config"
    main.write_text(f'Include "{(sub / "inc.conf").as_posix()}" # trailing\n', encoding="utf-8")
    findings = check_reader_ssh(HostReader(ssh_path=main))[0]
    assert any(f.severity != "ok" for f in findings)
