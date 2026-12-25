"""`keyword=value` (no whitespace) parses like `keyword value`."""

from sysguard.checks import check_ssh_config


def test_equals_form_matches_space_form():
    eq = check_ssh_config("PermitRootLogin=yes\n")
    sp = check_ssh_config("PermitRootLogin yes\n")
    assert [f.check for f in eq] == ["ssh.root_login"]
    assert [f.check for f in eq] == [f.check for f in sp]
    assert not any(f.detail.get("reason") == "no-argument" for f in eq)


def test_equals_with_empty_value_is_still_no_argument():
    (finding,) = check_ssh_config("PermitRootLogin=\n")
    assert finding.detail["reason"] == "no-argument"
