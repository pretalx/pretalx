from contextlib import nullcontext
from types import SimpleNamespace

import pytest
from django.core.exceptions import ValidationError
from kombu.exceptions import OperationalError

from pretalx.mail.domain import send as mail_send
from pretalx.mail.domain.send import send_draft
from pretalx.mail.enums import QueuedMailStates

pytestmark = pytest.mark.unit


class _FakeSpeakersQuery:
    def __init__(self, speakers):
        self._speakers = speakers

    def select_related(self, *fields):
        return self._speakers


def _make_mail(
    *,
    adding=False,
    state=QueuedMailStates.DRAFT,
    event=None,
    sent=None,
    speakers=(),
):
    mail = SimpleNamespace(
        pk=42,
        _state=SimpleNamespace(adding=adding),
        state=state,
        event=event,
        sent=sent,
        error_data="old error",
        error_timestamp="old ts",
        to_speakers=_FakeSpeakersQuery(list(speakers)),
        saved_updates=[],
        failed_exc=None,
        logged=[],
    )
    mail.save = lambda *, update_fields=None: mail.saved_updates.append(update_fields)
    mail.mark_failed = lambda exc: setattr(mail, "failed_exc", exc)
    mail.log_action = lambda action, **kwargs: mail.logged.append((action, kwargs))
    return mail


def test_send_draft_requires_persisted_mail():
    mail = _make_mail(adding=True)

    with pytest.raises(RuntimeError, match="requires a persisted mail"):
        send_draft(mail)


@pytest.mark.parametrize("state", (QueuedMailStates.SENT, QueuedMailStates.SENDING))
def test_send_draft_rejects_already_sent_or_sending(state):
    mail = _make_mail(state=state)

    with pytest.raises(ValidationError):
        send_draft(mail)


def test_send_draft_returns_early_when_pre_send_marks_sent_without_updating_state(monkeypatch):
    event = SimpleNamespace(pk=1)
    mail = _make_mail(event=event)

    def fake_pre_send(*, sender, mail):
        mail.sent = "2025-01-01T00:00:00Z"

    monkeypatch.setattr(mail_send.transaction, "atomic", lambda: nullcontext())
    monkeypatch.setattr(
        mail_send,
        "queuedmail_pre_send",
        SimpleNamespace(send_robust=fake_pre_send),
    )
    apply_calls = []
    monkeypatch.setattr(
        mail_send.task_send_draft,
        "apply_async",
        lambda **kwargs: apply_calls.append(kwargs),
    )

    send_draft(mail)

    assert mail.state == QueuedMailStates.SENT
    assert mail.saved_updates == [["state", "sent"]]
    assert apply_calls == []


@pytest.mark.parametrize(
    ("sent_value", "new_state"),
    (
        ("2025-01-01T00:00:00Z", QueuedMailStates.SENT),
        (None, QueuedMailStates.SENDING),
    ),
)
def test_send_draft_returns_early_when_pre_send_already_set_sent_or_sending(
    monkeypatch, sent_value, new_state
):
    event = SimpleNamespace(pk=1)
    mail = _make_mail(event=event)

    def fake_pre_send(*, sender, mail):
        mail.sent = sent_value
        mail.state = new_state

    monkeypatch.setattr(mail_send.transaction, "atomic", lambda: nullcontext())
    monkeypatch.setattr(
        mail_send,
        "queuedmail_pre_send",
        SimpleNamespace(send_robust=fake_pre_send),
    )

    send_draft(mail)

    assert mail.saved_updates == []


@pytest.mark.parametrize("exc_cls", (OSError, OperationalError))
def test_send_draft_marks_failed_when_celery_dispatch_errors(monkeypatch, exc_cls):
    mail = _make_mail(event=None)
    monkeypatch.setattr(mail_send.transaction, "atomic", lambda: nullcontext())

    def failing_apply_async(**kwargs):
        raise exc_cls("broker down")

    monkeypatch.setattr(mail_send.task_send_draft, "apply_async", failing_apply_async)

    send_draft(mail)

    assert mail.state == QueuedMailStates.SENDING
    assert mail.error_data is None
    assert mail.error_timestamp is None
    assert mail.saved_updates == [["state", "error_data", "error_timestamp"]]
    assert isinstance(mail.failed_exc, exc_cls)
    assert mail.logged == []


def test_send_draft_dispatches_logs_and_fires_post_send_with_and_without_event(monkeypatch):
    monkeypatch.setattr(mail_send.transaction, "atomic", lambda: nullcontext())
    pre_calls = []
    post_calls = []
    monkeypatch.setattr(
        mail_send,
        "queuedmail_pre_send",
        SimpleNamespace(send_robust=lambda **kw: pre_calls.append(kw)),
    )
    monkeypatch.setattr(
        mail_send,
        "queuedmail_post_send",
        SimpleNamespace(send_robust=lambda **kw: post_calls.append(kw)),
    )
    apply_calls = []
    monkeypatch.setattr(
        mail_send.task_send_draft,
        "apply_async",
        lambda **kw: apply_calls.append(kw),
    )

    speaker = SimpleNamespace(pk=9, effective_email="ada@example.com")
    event = SimpleNamespace(pk=1)
    requestor = SimpleNamespace(pk=3)
    mail_with_event = _make_mail(event=event, speakers=[speaker])

    send_draft(mail_with_event, requestor=requestor, orga=False)

    assert apply_calls == [{"args": [42], "ignore_result": True}]
    assert mail_with_event.logged == [
        (
            "pretalx.mail.sent",
            {
                "person": requestor,
                "orga": False,
                "data": {"to_speakers": [(9, "ada@example.com")]},
            },
        )
    ]
    assert len(pre_calls) == 1
    assert len(post_calls) == 1

    mail_no_event = _make_mail(event=None)
    send_draft(mail_no_event)
    assert len(pre_calls) == 1
    assert len(post_calls) == 1
