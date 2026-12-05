"""V2-033 (send_draft) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: mail._state.adding, mail.state ban đầu, mail.event, pre_send handler, task_send_draft.apply_async (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U096 (send_draft) — Bộ test Phân hoạch
import pytest
from django.core.exceptions import ValidationError
from django.utils.timezone import now
from pretalx.mail.domain import send
from pretalx.mail.domain.send import send_draft
from pretalx.mail.enums import QueuedMailStates
from pretalx.mail.models import QueuedMail
from tests.factories import QueuedMailFactory, SpeakerFactory, UserFactory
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
def mocks(mocker):
    return {
        "apply": mocker.patch.object(send.task_send_draft, "apply_async"),
        "pre": mocker.patch.object(send.queuedmail_pre_send, "send_robust"),
        "post": mocker.patch.object(send.queuedmail_post_send, "send_robust"),
        "log": mocker.patch.object(QueuedMail, "log_action"),
    }


def test_U096_BB_01(mocks):
    mail = QueuedMailFactory(event=None)
    speaker = SpeakerFactory()
    mail.to_speakers.add(speaker)
    user = UserFactory()
    send_draft(mail, requestor=user)
    mocks["pre"].assert_not_called()
    mocks["post"].assert_not_called()
    mail.refresh_from_db()
    assert mail.state == QueuedMailStates.SENDING
    assert mail.error_data is None and mail.error_timestamp is None
    mocks["apply"].assert_called_once_with(args=[mail.pk], ignore_result=True)
    mocks["log"].assert_called_once_with(
        "pretalx.mail.sent",
        person=user,
        orga=True,
        data={"to_speakers": [(speaker.pk, speaker.effective_email)]},
    )


def test_U096_BB_02(mocks, mocker):
    mail = QueuedMailFactory()
    mocks["pre"].side_effect = lambda sender, mail: setattr(mail, "sent", now())
    save = mocker.spy(mail, "save")
    send_draft(mail)
    save.assert_called_once_with(update_fields=["state", "sent"])
    mail.refresh_from_db()
    assert mail.state == QueuedMailStates.SENT
    mocks["apply"].assert_not_called()
    mocks["log"].assert_not_called()


def test_U096_BB_03(mocks, mocker):
    mail = QueuedMailFactory()
    mocks["pre"].side_effect = lambda sender, mail: setattr(
        mail, "state", QueuedMailStates.SENDING
    )
    save = mocker.spy(mail, "save")
    send_draft(mail)
    save.assert_not_called()
    mocks["apply"].assert_not_called()


def test_U096_BB_04():
    with pytest.raises(RuntimeError, match="send_draft requires a persisted mail"):
        send_draft(QueuedMail())


def test_U096_BB_05():
    mail = QueuedMailFactory(state=QueuedMailStates.SENT)
    with pytest.raises(
        ValidationError,
        match="This email has been sent already. It cannot be sent again.",
    ):
        send_draft(mail)


def test_U096_BB_06(mocks, mocker):
    mail = QueuedMailFactory()
    exc = OSError("broker down")
    mocks["apply"].side_effect = exc
    failed = mocker.patch.object(mail, "mark_failed")
    send_draft(mail)
    failed.assert_called_once_with(exc)
    mocks["log"].assert_not_called()
    mocks["post"].assert_not_called()
