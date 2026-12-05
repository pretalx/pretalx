# U245 (task_create_mails_for_template) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('extra', [{'event_id': 5}], ids=['U245-BB-01'])
def test_create_mails_empty(template, extra):
    result = tasks.task_create_mails_for_template(
        template_id=template.pk, recipients=[], **extra
    )
    assert result == {"count": 0, "render_failures": 0, "skip_queue": False}


def test_U245_BB_02(template, send_draft):
    speaker = SpeakerFactory(event=template.event)
    result = tasks.task_create_mails_for_template(
        template_id=template.pk,
        recipients=[{"speaker_id": speaker.pk}],
        skip_queue=True,
    )
    mail = QueuedMail.objects.get(event=template.event)
    send_draft.assert_called_once_with(mail)
    assert result == {"count": 1, "render_failures": 0, "skip_queue": True}


def test_U245_BB_03():
    with pytest.raises(MailTemplate.DoesNotExist):
        tasks.task_create_mails_for_template(template_id=99999, recipients=[])


def test_U245_BB_04(template, send_draft, mocker):
    send_draft.side_effect = RuntimeError("boom")
    log_exc = mocker.patch.object(tasks.logger, "exception")
    speakers = SpeakerFactory.create_batch(2, event=template.event)
    result = tasks.task_create_mails_for_template(
        template_id=template.pk,
        recipients=[{"speaker_id": s.pk} for s in speakers],
        skip_queue=True,
    )
    assert send_draft.call_count == 2
    assert log_exc.call_count == 2
    assert all(c.args[0] == "Failed to send mail %d" for c in log_exc.call_args_list)
    assert result["count"] == 2
