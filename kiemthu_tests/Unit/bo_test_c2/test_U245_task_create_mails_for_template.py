# U245 (task_create_mails_for_template) — Bộ test Hộp trắng (C2)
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


def test_task_create_mails_for_template_queues_without_sending(monkeypatch):
    event = SimpleNamespace(slug="conf")
    template = SimpleNamespace(pk=7, event=event)
    sent = []

    monkeypatch.setattr(
        mail_models.MailTemplate,
        "objects",
        SimpleNamespace(
            with_scopes_disabled=lambda: SimpleNamespace(get=lambda pk: template)
        ),
    )
    monkeypatch.setattr(mail_tasks, "scope", lambda event=None: nullcontext())
    monkeypatch.setattr(
        mail_queue,
        "bulk_create_drafts",
        lambda tmpl, recs, progress=None: ([SimpleNamespace(pk=1)], 2),
    )
    monkeypatch.setattr(mail_send, "send_draft", lambda mail: sent.append(mail))

    result = mail_tasks.task_create_mails_for_template.run(
        template_id=7,
        recipients=[{"email": "a@example.com"}],
        skip_queue=False,
    )

    assert result == {"count": 1, "render_failures": 2, "skip_queue": False}
    assert sent == []


def test_task_create_mails_for_template_sends_and_logs_failures(monkeypatch):
    event = SimpleNamespace(slug="conf")
    template = SimpleNamespace(pk=7, event=event)
    mail_ok = SimpleNamespace(pk=11)
    mail_err = SimpleNamespace(pk=12)
    sent = []
    logged = []

    monkeypatch.setattr(
        mail_models.MailTemplate,
        "objects",
        SimpleNamespace(
            with_scopes_disabled=lambda: SimpleNamespace(get=lambda pk: template)
        ),
    )
    monkeypatch.setattr(mail_tasks, "scope", lambda event=None: nullcontext())
    monkeypatch.setattr(
        mail_queue,
        "bulk_create_drafts",
        lambda tmpl, recs, progress=None: ([mail_ok, mail_err], 0),
    )

    def fake_send(mail):
        if mail is mail_err:
            raise RuntimeError("smtp error")
        sent.append(mail)

    monkeypatch.setattr(mail_send, "send_draft", fake_send)
    monkeypatch.setattr(
        mail_tasks.logger, "exception", lambda msg, pk: logged.append((msg, pk))
    )

    result = mail_tasks.task_create_mails_for_template.run(
        template_id=7,
        recipients=[],
        skip_queue=True,
    )

    assert result == {"count": 2, "render_failures": 0, "skip_queue": True}
    assert sent == [mail_ok]
    assert logged == [("Failed to send mail %d", 12)]
