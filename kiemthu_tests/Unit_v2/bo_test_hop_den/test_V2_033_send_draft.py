"""V2-033 (send_draft) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): mail._state.adding, mail.state ban đầu, mail.event, pre_send handler, task_send_draft.apply_async
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import ValidationError
from django.utils.timezone import now

from pretalx.mail.domain import send
from pretalx.mail.domain.send import send_draft
from pretalx.mail.enums import QueuedMailStates


class _FakeSpeakersQuery:
    def __init__(self, speakers):
        self._speakers = list(speakers)

    def select_related(self, *fields):
        return list(self._speakers)


def _make_mail(
    *,
    pk=42,
    adding=False,
    state=QueuedMailStates.DRAFT,
    event=None,
    sent=None,
    speakers=(),
):
    return SimpleNamespace(
        pk=pk,
        _state=SimpleNamespace(adding=adding),
        state=state,
        event=event,
        sent=sent,
        error_data="old error",
        error_timestamp="old ts",
        to_speakers=_FakeSpeakersQuery(speakers),
        save=MagicMock(),
        mark_failed=MagicMock(),
        log_action=MagicMock(),
    )


@pytest.fixture(autouse=True)
def noop_atomic(monkeypatch):
    monkeypatch.setattr(send.transaction, "atomic", lambda: nullcontext())


@pytest.fixture
def mocks(mocker):
    return {
        "apply": mocker.patch.object(send.task_send_draft, "apply_async"),
        "pre": mocker.patch.object(send.queuedmail_pre_send, "send_robust"),
        "post": mocker.patch.object(send.queuedmail_post_send, "send_robust"),
    }


def test_V2_033_BB_01(mocks):
    speaker = SimpleNamespace(pk=99, effective_email="speaker@example.com")
    mail = _make_mail(pk=10, event=None, speakers=[speaker])
    user = SimpleNamespace(pk=1)
    send_draft(mail, requestor=user)
    mocks["pre"].assert_not_called()
    mocks["post"].assert_not_called()
    assert mail.state == QueuedMailStates.SENDING
    assert mail.error_data is None and mail.error_timestamp is None
    mail.save.assert_called_once_with(update_fields=["state", "error_data", "error_timestamp"])
    mocks["apply"].assert_called_once_with(args=[mail.pk], ignore_result=True)
    mail.log_action.assert_called_once_with(
        "pretalx.mail.sent",
        person=user,
        orga=True,
        data={"to_speakers": [(speaker.pk, speaker.effective_email)]},
    )


def test_V2_033_BB_02(mocks):
    mail = _make_mail(event=SimpleNamespace(pk=1))
    mocks["pre"].side_effect = lambda sender, mail: setattr(mail, "sent", now())
    send_draft(mail)
    mail.save.assert_called_once_with(update_fields=["state", "sent"])
    assert mail.state == QueuedMailStates.SENT
    mocks["apply"].assert_not_called()
    mail.log_action.assert_not_called()


def test_V2_033_BB_03(mocks):
    mail = _make_mail(event=SimpleNamespace(pk=1))
    mocks["pre"].side_effect = lambda sender, mail: setattr(
        mail, "state", QueuedMailStates.SENDING
    )
    send_draft(mail)
    mail.save.assert_not_called()
    mocks["apply"].assert_not_called()


def test_V2_033_BB_04():
    with pytest.raises(RuntimeError, match="send_draft requires a persisted mail"):
        send_draft(_make_mail(adding=True))


def test_V2_033_BB_05():
    mail = _make_mail(state=QueuedMailStates.SENT)
    with pytest.raises(
        ValidationError,
        match="This email has been sent already. It cannot be sent again.",
    ):
        send_draft(mail)


def test_V2_033_BB_06(mocks):
    mail = _make_mail(event=SimpleNamespace(pk=1))
    exc = OSError("broker down")
    mocks["apply"].side_effect = exc
    send_draft(mail)
    mail.mark_failed.assert_called_once_with(exc)
    mail.log_action.assert_not_called()
    mocks["post"].assert_not_called()
