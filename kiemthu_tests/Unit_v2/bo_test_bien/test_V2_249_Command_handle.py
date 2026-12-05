# V2-249 (Command.handle) — Bộ test Biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.common.management.commands import sendtestemail

pytestmark = pytest.mark.unit


def _make_cmd():
    out, err = [], []
    cmd = SimpleNamespace(
        stdout=SimpleNamespace(write=out.append),
        stderr=SimpleNamespace(write=err.append),
        style=SimpleNamespace(SUCCESS=lambda m: m, ERROR=lambda m: m),
    )
    return cmd, out, err


@pytest.mark.parametrize(
    ("emails", "expected_count"),
    [
        ([], 0),
        (["u1@example.com"], 1),
        (["u1@example.com", "u2@example.com"], 2),
    ],
)
def test_v2_249_bva_email_list_length(monkeypatch, emails, expected_count):
    cmd, out, err = _make_cmd()
    calls = []
    monkeypatch.setattr(
        sendtestemail.task_send_transient, "apply", lambda **kw: calls.append(kw)
    )
    sendtestemail.Command.handle(cmd, email=emails)
    assert len(calls) == expected_count
    assert len(out) == expected_count
    assert err == []
