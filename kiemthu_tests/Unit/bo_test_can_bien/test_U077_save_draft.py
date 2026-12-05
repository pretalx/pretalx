# U077 (save_draft) — Bộ test Cận biên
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


def test_U077_BB_06(event, new_mail, mocker):
    s1 = SpeakerFactory(event=event, email="s1@x.org")
    s3 = SpeakerFactory(event=event, email="s3@x.org")
    s2 = mute_speaker(event, mocker)
    result = save_draft(new_mail, to_speakers=(s for s in [s1, s2, s3]))
    assert result is new_mail and set(new_mail.to_speakers.all()) == {s1, s3}
    assert s2.log_action.call_args.args[0] == "pretalx.mail.skipped"
