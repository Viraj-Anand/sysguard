from sysguard.checks import check_ssh_config


def test_quoted_yes_flagged():
    assert len(check_ssh_config('PermitRootLogin "yes"\n')) == 1


def test_quoted_no_ok():
    assert check_ssh_config('PermitRootLogin "no"\n') == []
