from unittest.mock import Mock

import pytest

from pretalx.common.exceptions import SendMailException
from pretalx.mail.domain import queue
from pretalx.mail.domain.queue import bulk_create_drafts, save_draft
from pretalx.mail.domain.render import render_template_to_mail
from pretalx.mail.enums import QueuedMailStates
from pretalx.mail.models import QueuedMail
from tests.factories import (
    EventFactory,
    MailTemplateFactory,
    SpeakerFactory,
    SubmissionFactory,
    TalkSlotFactory,
)

pytestmark = pytest.mark.django_db


@pytest.fixture
def event():
    return EventFactory(locales=["en", "de"], content_locales=["en", "de"])


@pytest.fixture
def new_mail(event):
    return QueuedMail(event=event, subject="S", text="T", to="")


def mute_speaker(event, mocker):
    speaker = SpeakerFactory(event=event, user=None, email="")
    mocker.patch.object(speaker, "log_action")
    return speaker


# ---------- save_draft ----------

def test_U077_BB_01(new_mail):
    assert save_draft(new_mail) is None
    assert new_mail.pk is None


def test_U077_BB_02(event, new_mail):
    s1 = SpeakerFactory(event=event, email="s1@x.org")
    sub = SubmissionFactory(event=event)
    attachments = [{"name": "a.txt", "content": "x", "content_type": "text/plain"}]
    result = save_draft(new_mail, to="a@x.org", to_speakers=[s1], submissions=[sub], attachments=attachments)
    assert result is new_mail and new_mail.pk is not None
    assert new_mail.to == "a@x.org"
    assert set(new_mail.to_speakers.all()) == {s1}
    assert set(new_mail.submissions.all()) == {sub}
    assert new_mail.attachments == attachments


def test_U077_BB_03(event, new_mail, mocker):
    warning = mocker.patch.object(queue.logger, "warning")
    new_mail.to, new_mail.attachments = "a@x.org", [{"name": "A"}]
    s2 = mute_speaker(event, mocker)
    result = save_draft(new_mail, to_speakers=[s2])
    assert result is new_mail and new_mail.pk is not None and new_mail.to == "a@x.org"
    assert not new_mail.to_speakers.exists()
    assert new_mail.attachments == [{"name": "A"}]
    s2.log_action.assert_called_once_with("pretalx.mail.skipped", orga=True, data={"subject": "S"})
    assert warning.call_args.args[0].startswith("Dropping mail recipient")


def test_U077_BB_04(event, new_mail):
    s1 = SpeakerFactory(event=event, email="s1@x.org")
    sub = SubmissionFactory(event=event)
    result = save_draft(new_mail, to_speakers=[s1], submissions=[sub])
    assert result is new_mail
    assert set(new_mail.to_speakers.all()) == {s1} and set(new_mail.submissions.all()) == {sub}


def test_U077_BB_05(event, new_mail, mocker):
    warning = mocker.patch.object(queue.logger, "warning")
    s2 = mute_speaker(event, mocker)
    assert save_draft(new_mail, to_speakers=[s2]) is None
    s2.log_action.assert_called_once_with("pretalx.mail.skipped", orga=True, data={"subject": "S"})
    assert warning.call_args.args[0].startswith("Dropping mail recipient")


def test_U077_BB_06(event, new_mail, mocker):
    s1 = SpeakerFactory(event=event, email="s1@x.org")
    s3 = SpeakerFactory(event=event, email="s3@x.org")
    s2 = mute_speaker(event, mocker)
    result = save_draft(new_mail, to_speakers=(s for s in [s1, s2, s3]))
    assert result is new_mail and set(new_mail.to_speakers.all()) == {s1, s3}
    assert s2.log_action.call_args.args[0] == "pretalx.mail.skipped"


# ---------- bulk_create_drafts ----------

@pytest.fixture
def template(event):
    return MailTemplateFactory(event=event, text="Hi {name}")


@pytest.fixture
def speaker(event):
    return SpeakerFactory(event=event, email="s@x.org")


@pytest.fixture
def render_spy(mocker):
    return mocker.patch.object(queue, "render_template_to_mail", wraps=render_template_to_mail)


@pytest.mark.parametrize("progress", [Mock(), None], ids=["U012-BB-01", "U012-BB-10"])
def test_bulk_create_drafts_empty(template, progress):
    assert bulk_create_drafts(template, [], progress=progress) == ([], 0)
    assert not QueuedMail.objects.exists()
    if progress:
        progress.assert_not_called()


@pytest.mark.parametrize("ma_tc", ["U012-BB-02", "U012-BB-11"], ids=["U012-BB-02", "U012-BB-11"])
def test_bulk_create_drafts_single(template, speaker, render_spy, ma_tc):
    mails, failures = bulk_create_drafts(template, [{"speaker_id": speaker.pk}])
    assert failures == 0 and len(mails) == 1
    assert mails[0].state == QueuedMailStates.DRAFT
    assert set(mails[0].to_speakers.all()) == {speaker}
    if ma_tc == "U012-BB-02":
        assert render_spy.call_args.kwargs["locale"] == "en"


def test_U012_BB_03(template, speaker):
    progress = Mock()
    mails, failures = bulk_create_drafts(template, [{"user_id": speaker.user_id}], progress=progress)
    assert failures == 0 and set(mails[0].to_speakers.all()) == {speaker}
    progress.assert_called_once_with(1, 1)


@pytest.fixture
def two_subs(event, speaker):
    sub5 = SubmissionFactory(event=event, content_locale="de")
    sub6 = SubmissionFactory(event=event, content_locale="de")
    return sub5, sub6


def test_U012_BB_04(event, speaker, two_subs, mocker, render_spy):
    sub5, sub6 = two_subs
    template = MailTemplateFactory(event=event, subject="S", text="T")
    slot = TalkSlotFactory(submission=sub5)
    mails, _ = bulk_create_drafts(template, [
        {"speaker_id": speaker.pk, "submission_id": sub5.pk, "slot_id": slot.pk},
        {"speaker_id": speaker.pk, "submission_id": sub6.pk},
    ])
    first, second = (c.kwargs for c in render_spy.call_args_list)
    assert first["locale"] == sub5.get_email_locale(speaker.effective_locale)
    assert first["context_kwargs"]["submission"] == sub5 and first["context_kwargs"]["slot"] == slot
    assert second["context_kwargs"]["submission"] == sub6 and "user" in second["context_kwargs"]
    assert len(mails) == 1 and QueuedMail.objects.count() == 1
    assert set(mails[0].submissions.all()) == {sub5, sub6}


def test_U012_BB_12(event, speaker, two_subs):
    sub5, sub6 = two_subs
    template = MailTemplateFactory(event=event, subject="S", text="T")
    mails, _ = bulk_create_drafts(template, [
        {"speaker_id": speaker.pk, "submission_id": sub5.pk},
        {"speaker_id": speaker.pk, "submission_id": sub6.pk},
    ])
    assert len(mails) == 1 and set(mails[0].submissions.all()) == {sub5, sub6}


def test_U012_BB_05(template):
    other = SpeakerFactory(email="o@x.org")
    assert bulk_create_drafts(template, [{"speaker_id": other.pk}]) == ([], 0)
    assert not QueuedMail.objects.exists()


def test_U012_BB_06(template, speaker, render_spy):
    foreign = SubmissionFactory()
    mails, _ = bulk_create_drafts(template, [{"speaker_id": speaker.pk, "submission_id": foreign.pk}])
    assert render_spy.call_args.kwargs["context_kwargs"]["submission"] is None
    assert len(mails) == 1 and not mails[0].submissions.exists()


def test_U012_BB_07(template, speaker, mocker):
    mocker.patch.object(queue, "render_template_to_mail", side_effect=SendMailException("x"))
    assert bulk_create_drafts(template, [{"speaker_id": speaker.pk}]) == ([], 1)
    assert not QueuedMail.objects.exists()


def test_U012_BB_13(event, template, speaker, mocker):
    speaker2 = SpeakerFactory(event=event, email="s2@x.org")
    calls = []

    def fake(*args, **kwargs):
        calls.append(1)
        if len(calls) == 1:
            raise SendMailException("x")
        return render_template_to_mail(*args, **kwargs)

    mocker.patch.object(queue, "render_template_to_mail", side_effect=fake)
    mails, failures = bulk_create_drafts(template, [{"speaker_id": speaker.pk}, {"speaker_id": speaker2.pk}])
    assert failures == 1 and len(mails) == 1
    assert set(mails[0].to_speakers.all()) == {speaker2}


@pytest.mark.xfail(reason="NGHI LỖI: entry thiếu speaker_id và user_id gây KeyError", strict=True)
def test_U012_BB_08(template):
    assert bulk_create_drafts(template, [{"submission_id": 5}]) == ([], 0)


@pytest.mark.xfail(reason="NGHI LỖI: speaker_id=0 (falsy) bị xử lý như thiếu -> KeyError 'user_id'", strict=True)
def test_U012_BB_09(template):
    assert bulk_create_drafts(template, [{"speaker_id": 0}]) == ([], 0)
