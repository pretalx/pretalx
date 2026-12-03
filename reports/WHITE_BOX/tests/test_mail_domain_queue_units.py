from contextlib import nullcontext
from types import SimpleNamespace

import pytest

from pretalx.common.exceptions import SendMailException
from pretalx.mail.domain import queue as mail_queue
from pretalx.mail.domain.queue import bulk_create_drafts, save_draft

pytestmark = pytest.mark.unit


class _DummyM2M:
    def __init__(self):
        self.added = []

    def add(self, *items):
        self.added.extend(items)


def _make_mail(*, to="", subject="Hello"):
    mail = SimpleNamespace(
        to=to,
        subject=subject,
        attachments=None,
        saved_force_insert=None,
        to_speakers=_DummyM2M(),
        submissions=_DummyM2M(),
    )

    def save(*, force_insert=False):
        mail.saved_force_insert = force_insert

    mail.save = save
    return mail


def test_save_draft_returns_none_when_no_recipients_remain():
    logged = []
    skipped_speaker = SimpleNamespace(
        code="SPK1",
        effective_email="",
        log_action=lambda action, **kwargs: logged.append((action, kwargs)),
    )
    mail = _make_mail(to="")

    result = save_draft(mail, to_speakers=[skipped_speaker])

    assert result is None
    assert mail.saved_force_insert is None
    assert logged == [
        ("pretalx.mail.skipped", {"orga": True, "data": {"subject": "Hello"}})
    ]


def test_save_draft_persists_with_to_attachments_speakers_and_submissions():
    valid_speaker = SimpleNamespace(code="SPK1", effective_email="ada@example.com")
    skipped_speaker = SimpleNamespace(
        code="SPK2",
        effective_email=None,
        log_action=lambda *args, **kwargs: None,
    )
    submission = SimpleNamespace(pk=10)
    mail = _make_mail()

    result = save_draft(
        mail,
        to="extra@example.com",
        to_speakers=[valid_speaker, skipped_speaker],
        submissions=[submission],
        attachments=[{"name": "a.txt"}],
    )

    assert result is mail
    assert mail.to == "extra@example.com"
    assert mail.attachments == [{"name": "a.txt"}]
    assert mail.saved_force_insert is True
    assert mail.to_speakers.added == [valid_speaker]
    assert mail.submissions.added == [submission]


def test_save_draft_persists_with_only_to_and_no_m2m():
    mail = _make_mail(to="ada@example.com")

    result = save_draft(mail)

    assert result is mail
    assert mail.saved_force_insert is True
    assert mail.to_speakers.added == []
    assert mail.submissions.added == []


class _FakeSpeaker:
    def __init__(self, *, pk, user_id, effective_locale):
        self.pk = pk
        self.user_id = user_id
        self.effective_locale = effective_locale


class _FakeQuerySet:
    def __init__(self, items):
        self._items = items

    def select_related(self, *fields):
        return self._items


class _FakeManager:
    def __init__(self, items):
        self._items = items

    def filter(self, **kwargs):
        return _FakeQuerySet(self._items)


def test_bulk_create_drafts_deduplicates_tracks_failures_and_progress(monkeypatch):
    event = SimpleNamespace(pk=1)
    template = SimpleNamespace(event=event)

    speaker1 = _FakeSpeaker(pk=10, user_id=100, effective_locale="en")
    speaker2 = _FakeSpeaker(pk=20, user_id=200, effective_locale="de")
    sub1 = SimpleNamespace(pk=1, get_email_locale=lambda loc: "fr")
    sub2 = SimpleNamespace(pk=2, get_email_locale=lambda loc: "es")
    slot1 = SimpleNamespace(pk=5)

    monkeypatch.setattr(
        mail_queue,
        "SpeakerProfile",
        SimpleNamespace(objects=_FakeManager([speaker1, speaker2])),
    )
    monkeypatch.setattr(
        mail_queue,
        "Submission",
        SimpleNamespace(objects=_FakeManager([sub1, sub2])),
    )
    monkeypatch.setattr(
        mail_queue,
        "TalkSlot",
        SimpleNamespace(objects=_FakeManager([slot1])),
    )
    monkeypatch.setattr(mail_queue, "Recipient", lambda spk: ("recipient", spk.pk))
    monkeypatch.setattr(mail_queue.transaction, "atomic", lambda: nullcontext())

    render_calls = []

    def fake_render(tpl, *, locale, context_kwargs):
        render_calls.append((locale, context_kwargs))
        if context_kwargs["user"] == ("recipient", 20):
            raise SendMailException("boom")
        return SimpleNamespace(subject="Subj", text="Body", locale=locale)

    monkeypatch.setattr(mail_queue, "render_template_to_mail", fake_render)

    saved_calls = []

    def fake_save_draft(mail, *, to_speakers, submissions):
        saved_calls.append((mail, to_speakers, submissions))
        return None if submissions == [] else mail

    monkeypatch.setattr(mail_queue, "save_draft", fake_save_draft)

    progress_calls = []
    recipients = [
        {"speaker_id": 10, "submission_id": 1, "slot_id": 5},
        {"user_id": 100, "submission_id": 2},
        {"speaker_id": 999},  # missing speaker -> skipped
        {"speaker_id": 20},  # raises SendMailException -> render_failures += 1
    ]

    saved_mails, failures = bulk_create_drafts(
        template,
        recipients,
        progress=lambda done, total: progress_calls.append((done, total)),
    )

    assert progress_calls == [(1, 4), (2, 4), (3, 4), (4, 4)]
    assert failures == 1
    assert len(saved_mails) == 1
    assert len(saved_calls) == 1
    assert saved_calls[0][1] == [speaker1]
    assert saved_calls[0][2] == [sub1, sub2]
    assert render_calls[0][0] == "fr"
    assert render_calls[1][0] == "es"
    assert render_calls[2][0] == "de"


def test_bulk_create_drafts_without_progress_and_save_draft_returning_none(monkeypatch):
    event = SimpleNamespace(pk=1)
    template = SimpleNamespace(event=event)
    speaker1 = _FakeSpeaker(pk=10, user_id=100, effective_locale="en")

    monkeypatch.setattr(
        mail_queue,
        "SpeakerProfile",
        SimpleNamespace(objects=_FakeManager([speaker1])),
    )
    monkeypatch.setattr(mail_queue, "Submission", SimpleNamespace(objects=_FakeManager([])))
    monkeypatch.setattr(mail_queue, "TalkSlot", SimpleNamespace(objects=_FakeManager([])))
    monkeypatch.setattr(mail_queue, "Recipient", lambda spk: ("recipient", spk.pk))
    monkeypatch.setattr(mail_queue.transaction, "atomic", lambda: nullcontext())
    monkeypatch.setattr(
        mail_queue,
        "render_template_to_mail",
        lambda tpl, *, locale, context_kwargs: SimpleNamespace(subject="S", text="B"),
    )
    monkeypatch.setattr(mail_queue, "save_draft", lambda *args, **kwargs: None)

    saved_mails, failures = bulk_create_drafts(template, [{"speaker_id": 10}])

    assert saved_mails == []
    assert failures == 0
