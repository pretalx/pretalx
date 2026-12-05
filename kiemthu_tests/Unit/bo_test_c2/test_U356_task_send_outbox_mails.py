# U356 (task_send_outbox_mails) — Bộ test Hộp trắng (C2)
from contextlib import nullcontext
from types import SimpleNamespace
import pytest
from pretalx.event import models as event_models
from pretalx.mail import tasks as mail_tasks
from pretalx.mail.domain import queue as mail_queue
from pretalx.mail.domain import send as mail_send
from pretalx.mail import models as mail_models
from pretalx.person import models as person_models


pytestmark = pytest.mark.unit


@pytest.mark.parametrize("requestor_id", (None, 99))
def test_task_send_outbox_mails_resolves_optional_requestor(monkeypatch, requestor_id):
    event = SimpleNamespace(pk=5)
    requestor = SimpleNamespace(pk=99) if requestor_id else None
    calls = []

    monkeypatch.setattr(mail_tasks, "scopes_disabled", lambda: nullcontext())
    monkeypatch.setattr(mail_tasks, "scope", lambda event=None: nullcontext())
    monkeypatch.setattr(
        event_models.Event,
        "objects",
        SimpleNamespace(get=lambda pk: event),
    )
    monkeypatch.setattr(
        person_models.User,
        "objects",
        SimpleNamespace(
            filter=lambda pk=None: SimpleNamespace(first=lambda: requestor)
        ),
    )
    monkeypatch.setattr(
        mail_queue,
        "send_outbox_mails",
        lambda **kwargs: calls.append(kwargs) or {"sent": len(kwargs["mail_pks"])},
    )

    result = mail_tasks.task_send_outbox_mails.run(
        event_id=5, mail_pks=[1, 2], requestor_id=requestor_id
    )

    assert result == {"sent": 2}
    assert calls[0]["event"] is event
    assert calls[0]["mail_pks"] == [1, 2]
    assert calls[0]["requestor"] is requestor
