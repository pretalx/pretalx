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


# ---------- task_create_mails_for_template ----------

@pytest.mark.parametrize(
    "extra", [{"event_id": 5}, {}], ids=["U245-BB-01", "U245-BB-05"]
)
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


def test_U245_BB_06(template, send_draft):
    speaker = SpeakerFactory(event=template.event)
    result = tasks.task_create_mails_for_template(
        template_id=template.pk, recipients=[{"speaker_id": speaker.pk}]
    )
    assert result == {"count": 1, "render_failures": 0, "skip_queue": False}
    mails = QueuedMail.objects.filter(event=template.event)
    assert mails.count() == 1 and mails[0].state == QueuedMailStates.DRAFT
    send_draft.assert_not_called()


# ---------- task_send_outbox_mails ----------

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


def test_U356_BB_05(event, outbox):
    result = tasks.task_send_outbox_mails(event_id=event.pk, mail_pks=[])
    assert outbox.call_args.kwargs["mail_pks"] == []
    assert result is outbox.return_value


def test_U356_BB_06(event, outbox):
    outbox.return_value = 1
    result = tasks.task_send_outbox_mails(event_id=event.pk, mail_pks=[7])
    assert outbox.call_args.kwargs["mail_pks"] == [7]
    assert result == 1
