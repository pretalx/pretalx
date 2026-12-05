# U077 (save_draft) — Bộ test Hộp trắng (C2)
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
