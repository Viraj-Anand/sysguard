"""sshd accepts optional whitespace around a single `=` separator."""

import pytest

from sysguard.checks import check_ssh_config


@pytest.mark.parametrize(
    "line",
    [
        "PermitRootLogin = yes",
        "PermitRootLogin= yes",
        "PermitRootLogin =yes",
        "PermitRootLogin=yes",
        "PermitRootLogin yes",
        "PermitRootLogin = yes # why",
    ],
)
def test_all_separator_forms_flag_root_login(line):
    findings = check_ssh_config(line + "\n")
    assert [f.check for f in findings] == ["ssh.root_login"]


@pytest.mark.parametrize("line", ["PermitRootLogin=", "PermitRootLogin =", "PermitRootLogin = # c"])
def test_empty_value_is_no_argument(line):
    (finding,) = check_ssh_config(line + "\n")
    assert finding.detail["reason"] == "no-argument"


def test_spaced_equals_match_scope():
    findings = check_ssh_config("Match User bob\nPermitRootLogin = yes\n")
    assert [f.check for f in findings] == ["ssh.root_login"]
