# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-172` (`send_transient`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/mail/domain/send.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_172_send_transient.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Trạng thái chưa lưu của email (mail._state.adding) | P1: True (email chưa lưu CSDL) → tiếp tục gửi | P2: False (email đã lưu CSDL) → ném RuntimeError |
| Người nhận email (mail.to) | P1: có ít nhất 1 địa chỉ hợp lệ sau to_recipients → lên lịch gửi | P2: rỗng hoặc không có địa chỉ hợp lệ → ném ValueError |
| Ép dùng cấu hình gửi toàn cục (force_global_backend) | P1: False (dùng cấu hình của mail.event nếu có); P2: True (luôn truyền event_id=None) | Không có |
| Sự kiện gắn với email (mail.event) | P1: có đối tượng sự kiện (có pk); P2: None (không gắn sự kiện → event_id=None) | Không có |
| Trạng thái hàng đợi gửi mail (apply_async) | P1: lên lịch thành công → cập nhật mail.sent và mail.state = SENT | P2: ném OSError hoặc OperationalError → ghi log lỗi và không đổi mail.sent hoặc mail.state |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-172-BB-01` | Phân hoạch | adding: P2 | mail._state.adding = False | send_transient(mail) | Ném RuntimeError('send_transient must not be called on a persisted mail') | Đúng như kết quả mong đợi | **Pass** |
| `V2-172-BB-02` | Phân hoạch | adding: P1; mail.to: P2 | mail._state.adding = True, mail.to = '' | send_transient(mail) | Ném ValueError('send_transient called with empty mail.to') | Đúng như kết quả mong đợi | **Pass** |
| `V2-172-BB-03` | Phân hoạch | adding: P1; mail.to: P1; force_global_backend: P1; mail.event: P1; broker: P1 | mail.event = Event(pk=7) | send_transient(mail, force_global_backend=False) | Gọi apply_async với event_id=7, ignore_result=True; gán mail.sent và mail.state == QueuedMailStates.SENT | Đúng như kết quả mong đợi | **Pass** |
| `V2-172-BB-04` | Phân hoạch | adding: P1; mail.to: P1; force_global_backend: P2; mail.event: P1; broker: P1 | mail.event = Event(pk=7) | send_transient(mail, force_global_backend=True) | Gọi apply_async với event_id=None; gán mail.sent và mail.state == QueuedMailStates.SENT | Đúng như kết quả mong đợi | **Pass** |
| `V2-172-BB-05` | Phân hoạch | adding: P1; mail.to: P1; force_global_backend: P1; mail.event: P2; broker: P1 | mail.event = None | send_transient(mail) | Gọi apply_async với event_id=None; gán mail.sent và mail.state == QueuedMailStates.SENT | Đúng như kết quả mong đợi | **Pass** |
| `V2-172-BB-06` | Phân hoạch | adding: P1; mail.to: P1; broker: P2 | apply_async ném OperationalError | send_transient(mail) | Ghi logger.exception, trả về None, mail.sent vẫn là None và mail.state không đổi thành SENT | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_172_send_transient.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_172_send_transient.py
"""V2-172 (send_transient) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): mail._state.adding, mail.to, force_global_backend & mail.event, trạng thái broker (apply_async)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from kombu.exceptions import OperationalError

from pretalx.mail.domain import send as send_domain

from pretalx.mail.enums import QueuedMailStates

pytestmark = pytest.mark.unit

def _make_mail(*, adding=True, to="a@example.com", event=None):
    return SimpleNamespace(
        _state=SimpleNamespace(adding=adding),
        subject="Hello",
        prefixed_subject="[Conf] Hello",
        text="Body",
        text_html="<p>Body</p>",
        to=to,
        reply_to="",
        cc="",
        bcc="",
        attachments=[],
        event=event,
        sent=None,
        state=QueuedMailStates.DRAFT,
    )

def _stub_deps(monkeypatch, apply_async_fn):
    monkeypatch.setattr(send_domain, "assert_rendered", lambda *a, **kw: None)
    monkeypatch.setattr(send_domain, "delivery_text", lambda m: m.text)
    monkeypatch.setattr(send_domain, "delivery_html", lambda m: m.text_html)
    monkeypatch.setattr(
        send_domain.mail_tasks,
        "task_send_transient",
        SimpleNamespace(apply_async=apply_async_fn),
    )

def test_V2_172_BB_01():
    mail = _make_mail(adding=False)
    with pytest.raises(RuntimeError, match="persisted mail"):
        send_domain.send_transient(mail)

def test_V2_172_BB_02(monkeypatch):
    _stub_deps(monkeypatch, lambda **kw: None)
    mail = _make_mail(adding=True, to="")
    with pytest.raises(ValueError, match="empty mail.to"):
        send_domain.send_transient(mail)

def test_V2_172_BB_03(monkeypatch):
    calls = []
    _stub_deps(monkeypatch, lambda **kw: calls.append(kw))
    mail = _make_mail(event=SimpleNamespace(pk=7))
    assert send_domain.send_transient(mail, force_global_backend=False) is None
    assert len(calls) == 1
    assert calls[0]["kwargs"]["event_id"] == 7
    assert calls[0]["ignore_result"] is True
    assert mail.sent is not None
    assert mail.state == QueuedMailStates.SENT

def test_V2_172_BB_04(monkeypatch):
    calls = []
    _stub_deps(monkeypatch, lambda **kw: calls.append(kw))
    mail = _make_mail(event=SimpleNamespace(pk=7))
    assert send_domain.send_transient(mail, force_global_backend=True) is None
    assert calls[0]["kwargs"]["event_id"] is None
    assert mail.sent is not None
    assert mail.state == QueuedMailStates.SENT

def test_V2_172_BB_05(monkeypatch):
    calls = []
    _stub_deps(monkeypatch, lambda **kw: calls.append(kw))
    mail = _make_mail(event=None)
    assert send_domain.send_transient(mail) is None
    assert calls[0]["kwargs"]["event_id"] is None
    assert mail.sent is not None
    assert mail.state == QueuedMailStates.SENT

def test_V2_172_BB_06(monkeypatch):
    logged = []

    def fail(**kw):
        raise OperationalError("broker down")

    _stub_deps(monkeypatch, fail)
    monkeypatch.setattr(send_domain.logger, "exception", lambda *a: logged.append(a))
    mail = _make_mail(event=SimpleNamespace(pk=7))
    assert send_domain.send_transient(mail) is None
    assert len(logged) == 1
    assert mail.sent is None
    assert mail.state == QueuedMailStates.DRAFT
```
