"""Match criteria are parsed as criterion/argument pairs, like sshd does.

sshd refuses a criterion with no argument ("Missing Match criteria for
User"), and `all` in argument position is a plain pattern (#108).
"""

import pytest

from sysguard.checks import check_ssh_config


def _invalid(text):
    return [f for f in check_ssh_config(text)
            if f.detail.get("reason") == "invalid-match-condition"]


@pytest.mark.parametrize("condition", (
    "User",
    "User alice Host",
    "User # comment",
    "User=",
))
def test_criterion_without_argument_is_unknown(condition):
    (finding,) = _invalid(f"Match {condition}\nPermitRootLogin yes\n")
    assert finding.severity == "unknown"


@pytest.mark.parametrize("condition", (
    "User alice Host all",
    "User alice Address all",
    "invalid-user",
    "invalid-user User bob",
    "User=alice Host=all",
))
def test_well_formed_conditions_are_accepted(condition):
    findings = check_ssh_config(f"Match {condition}\nPermitRootLogin yes\n")
    assert not _invalid(f"Match {condition}\n")
    (warning,) = [f for f in findings if f.check == "ssh.root_login"]
    assert warning.detail["scope"] == f"Match {condition}"
