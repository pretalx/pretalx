# U268 (PretalxAdminEmailHandler.emit) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.utils.log import AdminEmailHandler
from pretalx.common.exceptions import (
    PretalxAdminEmailHandler,
    PretalxCeleryExceptionReporter,
)


pytestmark = pytest.mark.unit


def test_admin_email_handler_emit_skips_500_path(monkeypatch):
    super_calls = []
    monkeypatch.setattr(
        AdminEmailHandler,
        "emit",
        lambda self, record: super_calls.append(record) or "sent",
    )
    handler = PretalxAdminEmailHandler()
    record_500 = SimpleNamespace(request=SimpleNamespace(path="/500"))

    assert handler.emit(record_500) is None
    assert super_calls == []


def test_admin_email_handler_emit_forwards_other_records(monkeypatch):
    super_calls = []
    monkeypatch.setattr(
        AdminEmailHandler,
        "emit",
        lambda self, record: super_calls.append(record) or "sent",
    )
    handler = PretalxAdminEmailHandler()
    record_other = SimpleNamespace(request=SimpleNamespace(path="/orga"))
    record_no_req = SimpleNamespace()

    assert handler.emit(record_other) == "sent"
    assert handler.emit(record_no_req) == "sent"
    assert super_calls == [record_other, record_no_req]
