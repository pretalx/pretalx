# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-082` (`MailTemplateForm.grouped_placeholders`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/mail/interfaces/forms/template.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_082_MailTemplateForm_grouped_placeholders.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng placeholder từ `get_valid_placeholders(ignore_data=True)` | Số lượng phần tử (bước nhảy 1) | 3 placeholder | 0 (không thể < 0), 1, 2 |
| Số ngữ cảnh bắt buộc của placeholder (`required_context`) | Số lượng phần tử (bước nhảy 1) | 3 ngữ cảnh | 0 (không thể < 0), 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trạng thái hiển thị (`placeholder.is_visible`), Chuỗi mẫu kết xuất từ `render_sample(self.event)`.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Từ điển placeholder từ `get_valid_placeholders(ignore_data=True)` | P1: Rỗng `{}` → `defaultdict(list)` rỗng; P2: Không rỗng | không có |
| Trạng thái hiển thị (`placeholder.is_visible`) | P1: `False` → bỏ qua; P2: `True` → render mẫu và phân nhóm | không có |
| Danh sách ngữ cảnh bắt buộc (`placeholder.required_context`) | P1: Khớp 1 khóa trong specificity (`"slot"`, `"submission"`, `"user"`, `"event"`, `"other"`); P2: Khớp nhiều khóa (vd `["event", "slot"]`) → ưu tiên khóa đứng trước (`"slot"`); P3: Không khớp khóa nào (vd `[]`, `["custom"]`) → vào nhóm `"other"` | không có |
| Chuỗi mẫu kết xuất từ `render_sample(self.event)` | P1: Chuỗi thường; P2: Chuỗi chứa HTML (`<b>x</b>`) → escape thành `&lt;b&gt;x&lt;/b&gt;` | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-082-BB-01` | Phân hoạch | placeholders: P1 (rỗng) | get_valid_placeholders trả về {} | MailTemplateForm.grouped_placeholders.func(form) | dict(result) == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-02` | Phân hoạch | is_visible: P1 (False) | 1 placeholder với is_visible=False | MailTemplateForm.grouped_placeholders.func(form) | dict(result) == {}, không gọi render_sample | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-03` | Phân hoạch | is_visible: P2; required_context: P1 (["event"]); render_sample: P2 (HTML) | 1 placeholder hiển thị, required_context=["event"], render_sample trả về "<b>Conf</b>" | MailTemplateForm.grouped_placeholders.func(form) | result["event"] == [ph], ph.rendered_sample == "&lt;b&gt;Conf&lt;/b&gt;" | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-04` | Phân hoạch | is_visible: P2; required_context: P2 (nhiều khóa ["event", "slot"]) | 1 placeholder hiển thị với required_context=["event", "slot"] | MailTemplateForm.grouped_placeholders.func(form) | Vào duy nhất nhóm "slot" ("event" không chứa ph) | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-05` | Phân hoạch | is_visible: P2; required_context: P3 (["unknown"]) | 1 placeholder hiển thị với required_context=["unknown"] | MailTemplateForm.grouped_placeholders.func(form) | Vào nhóm "other" (result["other"] == [ph]) | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-06` | Biên | len(placeholders) = 0 (min, P1) | get_valid_placeholders trả về {} | MailTemplateForm.grouped_placeholders.func(form) | dict(result) == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-07` | Cận biên | len(placeholders) = 1 (min+1, P2) | 1 placeholder hiển thị (required_context=["user"]) | MailTemplateForm.grouped_placeholders.func(form) | dict(result) == {"user": [p1]} | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-08` | Cận biên | len(placeholders) = 2 (nhiều phần tử cùng nhóm) | 2 placeholder hiển thị cùng required_context=["submission"] | MailTemplateForm.grouped_placeholders.func(form) | dict(result) == {"submission": [p1, p2]} | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-09` | Biên | len(required_context) = 0 ([], rơi vào other) | 1 placeholder hiển thị với required_context=[] | MailTemplateForm.grouped_placeholders.func(form) | dict(result) == {"other": [p1]} | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-10` | Cận biên | len(required_context) = 1 (["slot"]) | 1 placeholder hiển thị với required_context=["slot"] | MailTemplateForm.grouped_placeholders.func(form) | dict(result) == {"slot": [p1]} | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-11` | Cận biên | len(required_context) = 2 (["event", "submission"]) | 1 placeholder hiển thị với required_context=["event", "submission"] | MailTemplateForm.grouped_placeholders.func(form) | dict(result) == {"submission": [p1]} (ưu tiên "submission" trước "event") | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_082_MailTemplateForm_grouped_placeholders.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_082_MailTemplateForm_grouped_placeholders.py
"""V2-082 (MailTemplateForm.grouped_placeholders) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số lượng placeholder từ get_valid_placeholders(ignore_data=True), số ngữ cảnh bắt buộc (placeholder.required_context)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): placeholder.is_visible, placeholder.render_sample(self.event)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.mail.interfaces.forms.template import MailTemplateForm

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_placeholder(is_visible=True, required_context=(), sample="sample"):
    called = []

    def render_sample(event):
        called.append(event)
        return sample

    return SimpleNamespace(
        is_visible=is_visible,
        required_context=list(required_context),
        render_sample=render_sample,
        _called=called,
    )

def _make_form(placeholders, event="EV"):
    return SimpleNamespace(
        event=event,
        get_valid_placeholders=lambda ignore_data=True: placeholders,
    )

def test_V2_082_BB_01_empty_placeholders():
    form = _make_form({})
    res = MailTemplateForm.grouped_placeholders.func(form)
    assert dict(res) == {}

def test_V2_082_BB_02_invisible_placeholder_skipped():
    ph = _make_placeholder(is_visible=False, required_context=["event"], sample="X")
    form = _make_form({"p": ph})
    res = MailTemplateForm.grouped_placeholders.func(form)
    assert dict(res) == {}
    assert ph._called == []

def test_V2_082_BB_03_visible_html_escaped_and_grouped():
    ph = _make_placeholder(is_visible=True, required_context=["event"], sample="<b>Conf</b>")
    form = _make_form({"p": ph}, event="EV1")
    res = MailTemplateForm.grouped_placeholders.func(form)
    assert dict(res) == {"event": [ph]}
    assert ph.rendered_sample == "&lt;b&gt;Conf&lt;/b&gt;"
    assert ph._called == ["EV1"]

def test_V2_082_BB_04_multiple_contexts_picks_most_specific():
    ph = _make_placeholder(is_visible=True, required_context=["event", "slot"], sample="S")
    form = _make_form({"p": ph})
    res = MailTemplateForm.grouped_placeholders.func(form)
    assert dict(res) == {"slot": [ph]}

def test_V2_082_BB_05_unknown_context_falls_back_to_other():
    ph = _make_placeholder(is_visible=True, required_context=["unknown"], sample="U")
    form = _make_form({"p": ph})
    res = MailTemplateForm.grouped_placeholders.func(form)
    assert dict(res) == {"other": [ph]}

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _ph(required_context, sample="ok"):
    return SimpleNamespace(
        is_visible=True,
        required_context=list(required_context),
        render_sample=lambda event: sample,
    )

def _form(placeholders):
    return SimpleNamespace(
        event="EV",
        get_valid_placeholders=lambda ignore_data=True: placeholders,
    )

def test_V2_082_BB_06_boundary_zero_placeholders():
    res = MailTemplateForm.grouped_placeholders.func(_form({}))
    assert dict(res) == {}

def test_V2_082_BB_07_near_boundary_one_placeholder():
    p1 = _ph(["user"])
    res = MailTemplateForm.grouped_placeholders.func(_form({"a": p1}))
    assert dict(res) == {"user": [p1]}

def test_V2_082_BB_08_near_boundary_two_placeholders():
    p1 = _ph(["submission"])
    p2 = _ph(["submission"])
    res = MailTemplateForm.grouped_placeholders.func(_form({"a": p1, "b": p2}))
    assert dict(res) == {"submission": [p1, p2]}

def test_V2_082_BB_09_boundary_empty_required_context():
    p1 = _ph([])
    res = MailTemplateForm.grouped_placeholders.func(_form({"a": p1}))
    assert dict(res) == {"other": [p1]}

def test_V2_082_BB_10_near_boundary_single_required_context():
    p1 = _ph(["slot"])
    res = MailTemplateForm.grouped_placeholders.func(_form({"a": p1}))
    assert dict(res) == {"slot": [p1]}

def test_V2_082_BB_11_near_boundary_two_required_contexts():
    p1 = _ph(["event", "submission"])
    res = MailTemplateForm.grouped_placeholders.func(_form({"a": p1}))
    assert dict(res) == {"submission": [p1]}
```
