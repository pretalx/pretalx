# U356 (task_send_outbox_mails) — Bộ test Phân hoạch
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


def test_U356_BB_01(event, outbox):
    outbox.return_value = 3
    result = tasks.task_send_outbox_mails(
        event_id=event.pk, mail_pks=[1, 2, 3], requestor_id=None
    )
    kwargs = outbox.call_args.kwargs
    assert kwargs["event"] == event and kwargs["mail_pks"] == [1, 2, 3]
    assert kwargs["requestor"] is None
    assert isinstance(kwargs["progress"], partial)
    assert result == 3


def test_U356_BB_02(event, outbox):
    outbox.return_value = 0
    user = UserFactory()
    result = tasks.task_send_outbox_mails(
        event_id=event.pk, mail_pks=[], requestor_id=user.pk
    )
    kwargs = outbox.call_args.kwargs
    assert kwargs["event"] == event and kwargs["mail_pks"] == []
    assert kwargs["requestor"] == user
    assert result == 0


def test_U356_BB_03(event, outbox):
    tasks.task_send_outbox_mails(event_id=event.pk, mail_pks=[1], requestor_id=99999)
    assert outbox.call_args.kwargs["requestor"] is None


def test_U356_BB_04():
    with pytest.raises(Event.DoesNotExist):
        tasks.task_send_outbox_mails(event_id=99999, mail_pks=[])
