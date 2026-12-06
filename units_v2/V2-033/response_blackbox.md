# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-033` (`send_draft`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/mail/domain/send.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_033_send_draft.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Mail._state.adding | P1: False | P2: True → RuntimeError |
| Mail.state ban đầu | P1: DRAFT | P2: SENT/SENDING → ValidationError |
| Mail.event | P1: None (không gửi signal); P2: có event | — |
| Pre_send handler | P1: không gửi; P2: set mail.sent và state≠SENT → cập nhật SENT; P3: set state=SENDING/SENT | — |
| Task_send_draft.apply_async | P1: thành công | P2: OSError/OperationalError → mark_failed |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-033-BB-01` | Phân hoạch | mail._state.adding: P1; mail.state ban đầu: P1; mail.event: P1; pre_send handler: P1; task_send_draft.apply_async: P1 | mail đã lưu, state DRAFT, event=None, to_speakers=[S]; mock apply_async | send_draft(mail, requestor=u) | Không gửi queuedmail_pre_send/post_send; mail.state==SENDING, error_data=None, error_timestamp=None (DB); apply_async(args=[mail.pk], ignore_result=True); log_action 'pretalx.mail.sent' person=u orga=True data to_speakers=[(S.pk,S.effective_email)] | Đúng như kết quả mong đợi | **Pass** |
| `V2-033-BB-02` | Phân hoạch | mail._state.adding: P1; mail.state ban đầu: P1; mail.event: P2; pre_send handler: P2 | mail DRAFT, event E; receiver pre_send đặt mail.sent=now(), state vẫn DRAFT | send_draft(mail) | mail.state==SENT được lưu (update_fields state,sent); apply_async KHÔNG được gọi; không log 'pretalx.mail.sent' | Đúng như kết quả mong đợi | **Pass** |
| `V2-033-BB-03` | Phân hoạch | mail._state.adding: P1; mail.state ban đầu: P1; mail.event: P2; pre_send handler: P3 | mail DRAFT, event E; receiver đặt mail.state=SENDING, sent=None | send_draft(mail) | Return ngay; không save, không apply_async | Đúng như kết quả mong đợi | **Pass** |
| `V2-033-BB-04` | Phân hoạch | mail._state.adding: P2 | QueuedMail() chưa lưu | send_draft(mail) | RuntimeError 'send_draft requires a persisted mail' | Đúng như kết quả mong đợi | **Pass** |
| `V2-033-BB-05` | Phân hoạch | mail._state.adding: P1; mail.state ban đầu: P2 | mail đã lưu state=SENT | send_draft(mail) | ValidationError 'This email has been sent already. It cannot be sent again.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-033-BB-06` | Phân hoạch | mail._state.adding: P1; mail.state ban đầu: P1; mail.event: P2; pre_send handler: P1; task_send_draft.apply_async: P2 | mail DRAFT, event E; mock apply_async ném OSError('broker down') | send_draft(mail) | mail.mark_failed(exc) được gọi; không log_action; không gửi post_send | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_033_send_draft.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_033_send_draft.py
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
```
