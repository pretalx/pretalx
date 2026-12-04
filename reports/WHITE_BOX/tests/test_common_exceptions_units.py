from types import SimpleNamespace

import pytest
from django.utils.log import AdminEmailHandler

from pretalx.common.exceptions import (
    PretalxAdminEmailHandler,
    PretalxCeleryExceptionReporter,
)

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("celery_args", "expected"),
    (
        (None, ""),
        (("only-one",), ""),
        (([], {}), ""),
        ((["a", "b"], {"k": "v"}), "\nTask args: a, b\nTask kwargs: {'k': 'v'}"),
        ((42, {}), "\nTask args: 42"),
    ),
)
def test_celery_exception_reporter_get_extra_intro(celery_args, expected):
    reporter = PretalxCeleryExceptionReporter(
        request=None,
        exc_type=None,
        exc_value=None,
        tb=None,
        task_id="task-1",
        celery_args=celery_args,
    )

    assert reporter.get_extra_intro() == expected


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
