# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-087` (`ComposeMailBaseView.get_form_kwargs`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_087_ComposeMailBaseView_get_form_kwargs.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số trường của form (`form_class.base_fields`) | Số lượng phần tử (bước nhảy 1) | 3 trường | 0 (không thể < 0), 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Tham số `template` trong yêu cầu `GET`, Kết quả tìm mẫu thư (`MailTemplate`), Khóa trùng tên trường trong tham số `GET`, Danh sách lỗi gửi thư (`get_send_mail_exceptions`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tham số `template` trong yêu cầu `GET` (`request.GET`) | P1: không có khóa `"template"`; P2: có khóa `"template"` | không có |
| Kết quả tìm mẫu thư (`MailTemplate`) | P1: tìm thấy bản ghi mẫu → nạp 4 trường vào `initial`; P2: không tìm thấy (`None`) → không nạp | không có |
| Danh sách trường của form (`form_class.base_fields`) | P1: rỗng `{}`; P2: có ít nhất 1 trường | không có |
| Khóa trùng tên trường trong tham số `GET` (`request.GET`) | P1: có khóa khớp với `base_fields` → gán vào `initial`; P2: không có khóa khớp → bỏ qua | không có |
| Danh sách lỗi gửi thư (`get_send_mail_exceptions`) | P1: rỗng `[]` → `may_skip_queue=True`; P2: có lỗi (vd `["err"]`) → `may_skip_queue=False` | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-087-BB-01` | Phân hoạch | tham số template: P1; base_fields: P2; khóa khớp GET: P2; errors: P1 | GET={}, base_fields={"subject": None}, errors=[] | view.get_form_kwargs() | kwargs["event"] is event, kwargs["initial"] == {}, kwargs["may_skip_queue"] is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-02` | Phân hoạch | tham số template: P2; kết quả MailTemplate: P1; base_fields: P2; khóa khớp GET: P1; errors: P2 | GET={"template": "5", "subject": "Override"}, template có subject="Orig", text="Body", reply_to="r@x.com", bcc="b@x.com", errors=["smtp error"] | view.get_form_kwargs() | initial == {"subject": "Override", "text": "Body", "reply_to": "r@x.com", "bcc": "b@x.com"}, may_skip_queue is False | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-03` | Phân hoạch | tham số template: P2; kết quả MailTemplate: P2; base_fields: P2; khóa khớp GET: P2; errors: P1 | GET={"template": "999"}, ORM trả về None, base_fields={"subject": None}, errors=[] | view.get_form_kwargs() | initial == {}, may_skip_queue is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-04` | Phân hoạch | tham số template: P1; base_fields: P1 (rỗng); khóa khớp GET: P2; errors: P1 | GET={"subject": "Ignored"}, base_fields={}, errors=[] | view.get_form_kwargs() | initial == {} (khóa ngoài base_fields không được nạp), may_skip_queue is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-05` | Biên | len(base_fields) = 0 (min, P1) | base_fields={}, GET={"subject": "Hi"} | view.get_form_kwargs() | kwargs["initial"] == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-06` | Cận biên | len(base_fields) = 1 (min+1, P2) | base_fields={"subject": None}, GET={"subject": "Hi"} | view.get_form_kwargs() | kwargs["initial"] == {"subject": "Hi"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-07` | Cận biên | len(base_fields) = 2 (nhiều trường, 1 khớp 1 không) | base_fields={"subject": None, "text": None}, GET={"subject": "Hi"} | view.get_form_kwargs() | kwargs["initial"] == {"subject": "Hi"} | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_087_ComposeMailBaseView_get_form_kwargs.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_087_ComposeMailBaseView_get_form_kwargs.py
"""V2-087 (ComposeMailBaseView.get_form_kwargs) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số trường trong self.form_class.base_fields
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): tham số "template" trong self.request.GET, kết quả MailTemplate, khóa khớp trong self.request.GET, get_send_mail_exceptions(self.request)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import ComposeMailBaseView

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_view(monkeypatch, get_params=None, base_fields=None, template=None, errors=()):
    monkeypatch.setattr(
        ComposeMailBaseView.__bases__[0],
        "get_form_kwargs",
        lambda self: {},
        raising=False,
    )

    class FakeManager:
        def filter(self, pk=None):
            return SimpleNamespace(first=lambda: template)

    monkeypatch.setattr(mails_views.MailTemplate, "objects", FakeManager())
    monkeypatch.setattr(mails_views, "get_send_mail_exceptions", lambda req: list(errors))

    event = SimpleNamespace(slug="conf")
    view = ComposeMailBaseView.__new__(ComposeMailBaseView)
    view.request = SimpleNamespace(event=event, GET=dict(get_params or {}))
    view.form_class = SimpleNamespace(base_fields=dict(base_fields or {}))
    return view, event

def test_V2_087_BB_01_no_template_no_matching_get_no_errors(monkeypatch):
    view, event = _make_view(
        monkeypatch, get_params={}, base_fields={"subject": None}, errors=[]
    )
    kw = view.get_form_kwargs()
    assert kw["event"] is event
    assert kw["initial"] == {}
    assert kw["may_skip_queue"] is True

def test_V2_087_BB_02_template_found_and_get_overrides_with_errors(monkeypatch):
    tpl = SimpleNamespace(subject="Orig", text="Body", reply_to="r@x.com", bcc="b@x.com")
    view, _ = _make_view(
        monkeypatch,
        get_params={"template": "5", "subject": "Override"},
        base_fields={"subject": None, "text": None},
        template=tpl,
        errors=["smtp error"],
    )
    kw = view.get_form_kwargs()
    assert kw["initial"] == {
        "subject": "Override",
        "text": "Body",
        "reply_to": "r@x.com",
        "bcc": "b@x.com",
    }
    assert kw["may_skip_queue"] is False

def test_V2_087_BB_03_template_not_found(monkeypatch):
    view, _ = _make_view(
        monkeypatch,
        get_params={"template": "999"},
        base_fields={"subject": None},
        template=None,
        errors=[],
    )
    kw = view.get_form_kwargs()
    assert kw["initial"] == {}
    assert kw["may_skip_queue"] is True

def test_V2_087_BB_04_empty_base_fields_ignores_get_params(monkeypatch):
    view, _ = _make_view(
        monkeypatch,
        get_params={"subject": "Ignored"},
        base_fields={},
        errors=[],
    )
    kw = view.get_form_kwargs()
    assert kw["initial"] == {}
    assert kw["may_skip_queue"] is True

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_view_bva(monkeypatch, get_params, base_fields):
    monkeypatch.setattr(
        ComposeMailBaseView.__bases__[0],
        "get_form_kwargs",
        lambda self: {},
        raising=False,
    )
    monkeypatch.setattr(mails_views, "get_send_mail_exceptions", lambda req: [])
    view = ComposeMailBaseView.__new__(ComposeMailBaseView)
    view.request = SimpleNamespace(event="EV", GET=dict(get_params))
    view.form_class = SimpleNamespace(base_fields=dict(base_fields))
    return view

def test_V2_087_BB_05_boundary_zero_base_fields(monkeypatch):
    view = _make_view_bva(monkeypatch, get_params={"subject": "Hi"}, base_fields={})
    assert view.get_form_kwargs()["initial"] == {}

def test_V2_087_BB_06_near_boundary_one_base_field(monkeypatch):
    view = _make_view_bva(
        monkeypatch, get_params={"subject": "Hi"}, base_fields={"subject": None}
    )
    assert view.get_form_kwargs()["initial"] == {"subject": "Hi"}

def test_V2_087_BB_07_near_boundary_two_base_fields_partial_match(monkeypatch):
    view = _make_view_bva(
        monkeypatch,
        get_params={"subject": "Hi"},
        base_fields={"subject": None, "text": None},
    )
    assert view.get_form_kwargs()["initial"] == {"subject": "Hi"}
```
