from sysguard import cli


def test_perms_paths_dedupes(monkeypatch):
    seen = []
    monkeypatch.setattr(cli, "check_world_writable", lambda paths, *a: seen.append(paths) or [])
    cli.run(["--fail-on", "none", "--only", "perms", "--perms-paths", "/a,/b,/a"], reader=type("R", (), {"lstat": lambda self, p: None})())
    assert seen == [("/a", "/b")]
