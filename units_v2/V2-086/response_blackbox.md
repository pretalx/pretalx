# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-086` (`MailDetail.get_context_data`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_086_MailDetail_get_context_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Nhật ký lịch sử (`self.history_log_entries`) | P1: Có dữ liệu (vd `[log1]`) → bổ sung `context["tablist"]`; P2: Rỗng hoặc `None` → không có `"tablist"` | không có |
| Quyền thao tác (`self.permission_action`) | P1: `"edit"` → tạo `submit_buttons` và `submit_buttons_extra`; P2: Giá trị khác (vd `"view"`) → kiểm tra trạng thái thư | không có |
| Cờ báo lỗi của thư (`self.object.has_error`) | P1: `True` → nhãn `"Save and retry"`; P2: `False` → nhãn `"Save and send"` | không có |
| Trạng thái thư (`self.object.state`) | P1: `QueuedMailStates.DRAFT` → không tạo nút sao chép; P2: Khác `DRAFT` (vd `SENT`) → tạo `copy_to_draft_*` | không có |
| Mã mẫu thư liên kết (`self.object.template_id`) | P1: Có giá trị (vd `42`) → URL `?template=42` với method `"get"`; P2: `None` → URL `urls.copy` với method `"post"` | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-086-BB-01` | Phân hoạch | history_log_entries: P1; permission_action: P1 ("edit"); has_error: P2 (False) | history_log_entries=[1], history_tablist={"history": "History"}, permission_action="edit", object.has_error=False | view.get_context_data() | Có tablist gồm "email" và "history", nút gửi có nhãn "Save and send", có 2 submit_buttons_extra | Đúng như kết quả mong đợi | **Pass** |
| `V2-086-BB-02` | Phân hoạch | history_log_entries: P2; permission_action: P1 ("edit"); has_error: P1 (True) | history_log_entries=[], permission_action="edit", object.has_error=True | view.get_context_data() | Không có tablist, nút gửi có nhãn "Save and retry", có 2 submit_buttons_extra | Đúng như kết quả mong đợi | **Pass** |
| `V2-086-BB-03` | Phân hoạch | permission_action: P2 ("view"); state: P2 (SENT); template_id: P1 (42) | permission_action="view", object.state=SENT, object.template_id=42 | view.get_context_data() | copy_to_draft_url == "/orga/compose/?template=42", copy_to_draft_method == "get" | Đúng như kết quả mong đợi | **Pass** |
| `V2-086-BB-04` | Phân hoạch | permission_action: P2 ("view"); state: P2 (SENT); template_id: P2 (None) | permission_action="view", object.state=SENT, object.template_id=None | view.get_context_data() | copy_to_draft_url == "/orga/mail/1/copy/", copy_to_draft_method == "post" | Đúng như kết quả mong đợi | **Pass** |
| `V2-086-BB-05` | Phân hoạch | permission_action: P2 ("view"); state: P1 (DRAFT) | permission_action="view", object.state=DRAFT | view.get_context_data() | Không có submit_buttons, không có copy_to_draft_url | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_086_MailDetail_get_context_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_086_MailDetail_get_context_data.py
"""V2-086 (MailDetail.get_context_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.history_log_entries, self.permission_action, self.object.has_error, self.object.state, self.object.template_id
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.mail.enums import QueuedMailStates

from pretalx.orga.views.mails import MailDetail

def _make_view(
    monkeypatch,
    history_log_entries=(),
    permission_action="edit",
    has_error=False,
    state=QueuedMailStates.DRAFT,
    template_id=None,
):
    monkeypatch.setattr(
        MailDetail.__bases__[0],
        "get_context_data",
        lambda self, **kw: {"base": True, **kw},
        raising=False,
    )
    view = MailDetail.__new__(MailDetail)
    view.history_log_entries = list(history_log_entries)
    view.history_tablist = {"history": "History"}
    view.permission_action = permission_action
    view.object = SimpleNamespace(
        has_error=has_error,
        state=state,
        template_id=template_id,
        urls=SimpleNamespace(delete="/orga/mail/1/delete/", copy="/orga/mail/1/copy/"),
    )
    view.request = SimpleNamespace(
        event=SimpleNamespace(
            orga_urls=SimpleNamespace(compose_mails_sessions="/orga/compose/")
        )
    )
    return view

def test_V2_086_BB_01_edit_with_history_and_no_error(monkeypatch):
    view = _make_view(
        monkeypatch,
        history_log_entries=["log1"],
        permission_action="edit",
        has_error=False,
    )
    ctx = view.get_context_data()
    assert list(ctx["tablist"].keys()) == ["email", "history"]
    assert str(ctx["tablist"]["email"]) == "Email"
    assert len(ctx["submit_buttons"]) == 2
    assert str(ctx["submit_buttons"][1].label) == "Save and send"
    assert len(ctx["submit_buttons_extra"]) == 2

def test_V2_086_BB_02_edit_without_history_and_has_error(monkeypatch):
    view = _make_view(
        monkeypatch,
        history_log_entries=[],
        permission_action="edit",
        has_error=True,
    )
    ctx = view.get_context_data()
    assert "tablist" not in ctx
    assert str(ctx["submit_buttons"][1].label) == "Save and retry"
    assert len(ctx["submit_buttons_extra"]) == 2

def test_V2_086_BB_03_view_sent_with_template_id(monkeypatch):
    view = _make_view(
        monkeypatch,
        permission_action="view",
        state=QueuedMailStates.SENT,
        template_id=42,
    )
    ctx = view.get_context_data()
    assert ctx["copy_to_draft_url"] == "/orga/compose/?template=42"
    assert ctx["copy_to_draft_method"] == "get"

def test_V2_086_BB_04_view_sent_without_template_id(monkeypatch):
    view = _make_view(
        monkeypatch,
        permission_action="view",
        state=QueuedMailStates.SENT,
        template_id=None,
    )
    ctx = view.get_context_data()
    assert ctx["copy_to_draft_url"] == "/orga/mail/1/copy/"
    assert ctx["copy_to_draft_method"] == "post"

def test_V2_086_BB_05_view_draft_sets_no_action_buttons(monkeypatch):
    view = _make_view(
        monkeypatch,
        permission_action="view",
        state=QueuedMailStates.DRAFT,
    )
    ctx = view.get_context_data()
    assert "submit_buttons" not in ctx
    assert "copy_to_draft_url" not in ctx
```
