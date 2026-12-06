# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-085` (`OutboxSend.single_send`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_085_OutboxSend_single_send.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lỗi trả về từ `get_send_mail_exceptions(request)` | Số lượng phần tử (bước nhảy 1) | 0 lỗi | 0 (không lỗi; không thể < 0), 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Kết quả tìm thư theo mã (`queued_mails.get`), Trạng thái thư (`mail.state`), Tiêu đề yêu cầu HTMX (`HX-Request`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Kết quả tìm thư theo mã (`queued_mails.get`) | P1: Tìm thấy thư | P2: Ném `QueuedMail.DoesNotExist` → báo lỗi và chuyển hướng về `outbox` |
| Trạng thái thư (`mail.state`) | P1: `QueuedMailStates.DRAFT` → tiếp tục kiểm tra gửi | P2: Khác `DRAFT` (vd `QueuedMailStates.SENT`) → báo lỗi đã gửi và chuyển hướng về `outbox` |
| Danh sách lỗi gửi thư (`get_send_mail_exceptions`) | P1: Rỗng `[]` → tiến hành gửi thư | P2: Không rỗng (từ 1 lỗi trở lên) → ghi từng lỗi và chuyển hướng về `outbox` |
| Tiêu đề yêu cầu HTMX (`HX-Request`) | P1: Có giá trị đúng (vd `"true"`) → `HttpResponse(200)` kèm `HX-Trigger`; P2: Rỗng hoặc không có → ghi thông báo thành công và chuyển hướng về `outbox` | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-085-BB-01` | Phân hoạch | queued_mails.get: P2 (DoesNotExist) | queued_mails.get ném QueuedMail.DoesNotExist | OutboxSend.single_send(view, request) | Ghi 1 messages.error, không gọi send_draft, redirect 302 tới /orga/outbox/ | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-02` | Phân hoạch | mail.state: P2 (SENT) | mail.state = QueuedMailStates.SENT | OutboxSend.single_send(view, request) | Ghi messages.error "This email had been sent already.", không gọi send_draft, redirect 302 tới /orga/outbox/ | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-03` | Phân hoạch | mail.state: P1; errors: P2 (2 lỗi) | mail.state = DRAFT, get_send_mail_exceptions trả về ["Err 1", "Err 2"] | OutboxSend.single_send(view, request) | Ghi 2 messages.error tương ứng, không gọi send_draft, redirect 302 tới /orga/outbox/ | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-04` | Phân hoạch | mail.state: P1; errors: P1; HX-Request: P1 | mail.state = DRAFT, errors=[], headers={"HX-Request": "true"} | OutboxSend.single_send(view, request) | Gọi send_draft(mail, requestor=user), trả về HttpResponse(200) với HX-Trigger == "updateSidebarCount", không gọi messages.success | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-05` | Phân hoạch | mail.state: P1; errors: P1; HX-Request: P2 | mail.state = DRAFT, errors=[], headers={} | OutboxSend.single_send(view, request) | Gọi send_draft(mail, requestor=user), ghi messages.success, redirect 302 tới /orga/outbox/ | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-06` | Biên | len(errors) = 0 (min, P1) | mail.state = DRAFT, errors = [], headers = {} | OutboxSend.single_send(view, request) | Không có messages.error, gọi send_draft, ghi messages.success, redirect 302 | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-07` | Cận biên | len(errors) = 1 (min+1, P2) | mail.state = DRAFT, errors = ["Err 1"] | OutboxSend.single_send(view, request) | Ghi đúng 1 messages.error("Err 1"), không gọi send_draft, redirect 302 | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-08` | Cận biên | len(errors) = 2 (nhiều lỗi, P2) | mail.state = DRAFT, errors = ["Err 1", "Err 2"] | OutboxSend.single_send(view, request) | Ghi đúng 2 messages.error ("Err 1", "Err 2"), không gọi send_draft, redirect 302 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_085_OutboxSend_single_send.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_085_OutboxSend_single_send.py
"""V2-085 (OutboxSend.single_send) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số lỗi trả về từ get_send_mail_exceptions(request)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): kết quả queued_mails.get(pk=...), mail.state, request.headers.get("HX-Request")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.mail.enums import QueuedMailStates
from pretalx.mail.models import QueuedMail
from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import OutboxSend

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _setup(monkeypatch, mail=None, missing=False, errors=(), headers=None):
    err_msgs = []
    ok_msgs = []
    sent = []

    monkeypatch.setattr(mails_views.messages, "error", lambda req, msg: err_msgs.append(str(msg)))
    monkeypatch.setattr(mails_views.messages, "success", lambda req, msg: ok_msgs.append(str(msg)))
    monkeypatch.setattr(mails_views, "get_send_mail_exceptions", lambda req: list(errors))
    monkeypatch.setattr(
        mails_views, "send_draft", lambda m, requestor=None: sent.append((m, requestor))
    )

    def fake_get(pk=None):
        if missing:
            raise QueuedMail.DoesNotExist()
        return mail

    user = SimpleNamespace(email="orga@example.com")
    event = SimpleNamespace(
        queued_mails=SimpleNamespace(get=fake_get),
        orga_urls=SimpleNamespace(outbox="/orga/outbox/"),
    )
    request = SimpleNamespace(event=event, user=user, headers=headers or {})
    view = SimpleNamespace(request=request, kwargs={"pk": 1})
    return view, request, err_msgs, ok_msgs, sent

def test_V2_085_BB_01_missing_mail_shows_error_and_redirects(monkeypatch):
    view, request, err_msgs, ok_msgs, sent = _setup(monkeypatch, missing=True)
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert resp.url == "/orga/outbox/"
    assert len(err_msgs) == 1
    assert "does not exist" in err_msgs[0]
    assert sent == []

def test_V2_085_BB_02_already_sent_mail_shows_error(monkeypatch):
    mail = SimpleNamespace(state=QueuedMailStates.SENT)
    view, request, err_msgs, ok_msgs, sent = _setup(monkeypatch, mail=mail)
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert resp.url == "/orga/outbox/"
    assert err_msgs == ["This email had been sent already."]
    assert sent == []

def test_V2_085_BB_03_send_exceptions_abort_sending(monkeypatch):
    mail = SimpleNamespace(state=QueuedMailStates.DRAFT)
    view, request, err_msgs, ok_msgs, sent = _setup(
        monkeypatch, mail=mail, errors=["Err 1", "Err 2"]
    )
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert resp.url == "/orga/outbox/"
    assert err_msgs == ["Err 1", "Err 2"]
    assert sent == []

def test_V2_085_BB_04_htmx_request_returns_200_with_trigger(monkeypatch):
    mail = SimpleNamespace(state=QueuedMailStates.DRAFT)
    view, request, err_msgs, ok_msgs, sent = _setup(
        monkeypatch, mail=mail, errors=[], headers={"HX-Request": "true"}
    )
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 200
    assert resp["HX-Trigger"] == "updateSidebarCount"
    assert sent == [(mail, request.user)]
    assert err_msgs == []
    assert ok_msgs == []

def test_V2_085_BB_05_standard_request_sends_and_redirects(monkeypatch):
    mail = SimpleNamespace(state=QueuedMailStates.DRAFT)
    view, request, err_msgs, ok_msgs, sent = _setup(
        monkeypatch, mail=mail, errors=[], headers={}
    )
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert resp.url == "/orga/outbox/"
    assert sent == [(mail, request.user)]
    assert ok_msgs == ["The email has been sent."]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _setup_bva(monkeypatch, errors):
    err_msgs = []
    ok_msgs = []
    sent = []

    monkeypatch.setattr(mails_views.messages, "error", lambda req, msg: err_msgs.append(str(msg)))
    monkeypatch.setattr(mails_views.messages, "success", lambda req, msg: ok_msgs.append(str(msg)))
    monkeypatch.setattr(mails_views, "get_send_mail_exceptions", lambda req: list(errors))
    monkeypatch.setattr(
        mails_views, "send_draft", lambda m, requestor=None: sent.append(m)
    )

    mail = SimpleNamespace(state=QueuedMailStates.DRAFT)
    event = SimpleNamespace(
        queued_mails=SimpleNamespace(get=lambda pk=None: mail),
        orga_urls=SimpleNamespace(outbox="/orga/outbox/"),
    )
    request = SimpleNamespace(event=event, user="U", headers={})
    view = SimpleNamespace(request=request, kwargs={"pk": 1})
    return view, request, err_msgs, ok_msgs, sent

def test_V2_085_BB_06_boundary_zero_errors(monkeypatch):
    view, request, err_msgs, ok_msgs, sent = _setup_bva(monkeypatch, errors=[])
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert err_msgs == []
    assert len(sent) == 1
    assert ok_msgs == ["The email has been sent."]

def test_V2_085_BB_07_near_boundary_one_error(monkeypatch):
    view, request, err_msgs, ok_msgs, sent = _setup_bva(monkeypatch, errors=["Err 1"])
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert err_msgs == ["Err 1"]
    assert sent == []

def test_V2_085_BB_08_near_boundary_two_errors(monkeypatch):
    view, request, err_msgs, ok_msgs, sent = _setup_bva(monkeypatch, errors=["Err 1", "Err 2"])
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert err_msgs == ["Err 1", "Err 2"]
    assert sent == []
```
