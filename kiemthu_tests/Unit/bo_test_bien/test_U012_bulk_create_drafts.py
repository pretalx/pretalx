# U012 (bulk_create_drafts) — Bộ test Biên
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
from tests.factories import EventFactory, OrganiserFactory, UserFactory


@pytest.fixture
def organiser(db):
    return OrganiserFactory()

@pytest.fixture
def event(organiser):
    return EventFactory(organiser=organiser, name="Conf")

@pytest.fixture
def user(db):
    return UserFactory()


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

@pytest.fixture
def template(event):
    return MailTemplateFactory(event=event, text="Hi {name}")

@pytest.fixture
def speaker(event):
    return SpeakerFactory(event=event, email="s@x.org")

@pytest.fixture
def render_spy(mocker):
    return mocker.patch.object(queue, "render_template_to_mail", wraps=render_template_to_mail)

@pytest.fixture
def two_subs(event, speaker):
    sub5 = SubmissionFactory(event=event, content_locale="de")
    sub6 = SubmissionFactory(event=event, content_locale="de")
    return sub5, sub6


@pytest.mark.parametrize('progress', [None], ids=['U012-BB-10'])
def test_bulk_create_drafts_empty(template, progress):
    assert bulk_create_drafts(template, [], progress=progress) == ([], 0)
    assert not QueuedMail.objects.exists()
    if progress:
        progress.assert_not_called()


@pytest.mark.parametrize('ma_tc', ['U012-BB-11'], ids=['U012-BB-11'])
def test_bulk_create_drafts_single(template, speaker, render_spy, ma_tc):
    mails, failures = bulk_create_drafts(template, [{"speaker_id": speaker.pk}])
    assert failures == 0 and len(mails) == 1
    assert mails[0].state == QueuedMailStates.DRAFT
    assert set(mails[0].to_speakers.all()) == {speaker}
    if ma_tc == "U012-BB-02":
        assert render_spy.call_args.kwargs["locale"] == "en"
