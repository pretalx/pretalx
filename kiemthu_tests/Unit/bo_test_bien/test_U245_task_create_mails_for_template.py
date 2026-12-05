# U245 (task_create_mails_for_template) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('extra', [{}], ids=['U245-BB-05'])
def test_create_mails_empty(template, extra):
    result = tasks.task_create_mails_for_template(
        template_id=template.pk, recipients=[], **extra
    )
    assert result == {"count": 0, "render_failures": 0, "skip_queue": False}


def test_U245_BB_06(template, send_draft):
    speaker = SpeakerFactory(event=template.event)
    result = tasks.task_create_mails_for_template(
        template_id=template.pk, recipients=[{"speaker_id": speaker.pk}]
    )
    assert result == {"count": 1, "render_failures": 0, "skip_queue": False}
    mails = QueuedMail.objects.filter(event=template.event)
    assert mails.count() == 1 and mails[0].state == QueuedMailStates.DRAFT
    send_draft.assert_not_called()
