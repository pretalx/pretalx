# U356 (task_send_outbox_mails) — Bộ test Biên & Cận biên


from functools import partial


import pytest


from pretalx.event.models import Event


from pretalx.mail import tasks


from pretalx.mail.enums import QueuedMailStates


from pretalx.mail.models import MailTemplate, QueuedMail


from tests.factories import (
    EventFactory,
    MailTemplateFactory,
    SpeakerFactory,
    UserFactory,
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


@pytest.fixture(autouse=True)
def no_progress(mocker):
    mocker.patch.object(tasks, "progress_callback")


@pytest.fixture
def template():
    return MailTemplateFactory()


@pytest.fixture
def send_draft(mocker):
    return mocker.patch("pretalx.mail.domain.send.send_draft")


@pytest.fixture
def outbox(mocker):
    return mocker.patch("pretalx.mail.domain.queue.send_outbox_mails")


@pytest.fixture
def event():
    return EventFactory()


def test_U356_BB_05(event, outbox):
    result = tasks.task_send_outbox_mails(event_id=event.pk, mail_pks=[])
    assert outbox.call_args.kwargs["mail_pks"] == []
    assert result is outbox.return_value


def test_U356_BB_06(event, outbox):
    outbox.return_value = 1
    result = tasks.task_send_outbox_mails(event_id=event.pk, mail_pks=[7])
    assert outbox.call_args.kwargs["mail_pks"] == [7]
    assert result == 1
