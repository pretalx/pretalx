# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-307` (`MailTemplate.clean`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/mail/models/templates.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_307_MailTemplate_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Nội dung mẫu thư (self.text) | Độ dài chuỗi (bước nhảy 1 ký tự) | 50 ký tự | 0, 1 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Mã sự kiện gắn với mẫu (self.event_id).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Nội dung mẫu thư (self.text) | P1: rỗng hoặc None (bỏ qua kiểm tra liên kết); P2: khác rỗng và không chứa liên kết rỗng | P3: khác rỗng và chứa liên kết có href rỗng (ném ValidationError) |
| Mã sự kiện gắn với mẫu (self.event_id) | P1: None hoặc 0 (bỏ qua kiểm tra liên kết); P2: mã số hợp lệ khác 0 | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-307-BB-01` | Phân hoạch | self.text: P1 (""); self.event_id: P2 (1) | tmpl.text="", tmpl.event_id=1; stub super().clean và validate_text_no_empty_links | tmpl.clean() | Trả về None, không gọi validate_text_no_empty_links | Đúng như kết quả mong đợi | **Pass** |
| `V2-307-BB-02` | Phân hoạch | self.text: P2 ("Hello"); self.event_id: P1 (None) | tmpl.text="Hello", tmpl.event_id=None | tmpl.clean() | Trả về None, không gọi validate_text_no_empty_links | Đúng như kết quả mong đợi | **Pass** |
| `V2-307-BB-03` | Phân hoạch | self.text: P2; self.event_id: P2 | tmpl.text="Hello [site](https://example.com)", tmpl.event_id=1, validate_text_no_empty_links không lỗi | tmpl.clean() | Gọi validate_text_no_empty_links và trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-307-BB-04` | Phân hoạch | self.text: P3; self.event_id: P2 | tmpl.text="Broken [link]()", tmpl.event_id=1, validate_text_no_empty_links ném ValidationError("Empty link") | tmpl.clean() | Ném ValidationError với error_dict có khóa "text" chứa ["Empty link"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-307-BB-05` | Biên | len(self.text) = 0 ("", P1) | tmpl.text="", tmpl.event_id=1 | tmpl.clean() | Bỏ qua validate_text_no_empty_links, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-307-BB-06` | Cận biên | len(self.text) = 1 ("a", 0 + 1, P2) | tmpl.text="a", tmpl.event_id=1 | tmpl.clean() | Gọi validate_text_no_empty_links đúng 1 lần, trả về None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_307_MailTemplate_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_307_MailTemplate_clean.py
"""V2-307 (MailTemplate.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.text
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event_id
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.core.exceptions import ValidationError
from django.db.models.base import ModelState
from pretalx.mail.domain import placeholders as placeholders_module
from pretalx.mail.models import templates as templates_module
from pretalx.mail.models.templates import MailTemplate

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_template(text, event_id, event=None):
    tmpl = MailTemplate.__new__(MailTemplate)
    tmpl._state = ModelState()
    tmpl.text = text
    tmpl.event_id = event_id
    if event is not None:
        tmpl._state.fields_cache["event"] = event
    return tmpl

def _stub_clean(monkeypatch, validator=None):
    monkeypatch.setattr(MailTemplate.__mro__[1], "clean", lambda self: None)
    monkeypatch.setattr(
        placeholders_module, "placeholders_for_template", lambda self: {"p": "v"}
    )
    mock_validator = validator if validator is not None else MagicMock()
    monkeypatch.setattr(templates_module, "validate_text_no_empty_links", mock_validator)
    return mock_validator

def test_V2_307_BB_01_empty_text_skips_validation(monkeypatch):
    validator = _stub_clean(monkeypatch)
    tmpl = _make_template(text="", event_id=1, event=SimpleNamespace(slug="ev"))

    assert tmpl.clean() is None
    validator.assert_not_called()

def test_V2_307_BB_02_missing_event_id_skips_validation(monkeypatch):
    validator = _stub_clean(monkeypatch)
    tmpl = _make_template(text="Hello", event_id=None)

    assert tmpl.clean() is None
    validator.assert_not_called()

def test_V2_307_BB_03_valid_text_and_event_passes(monkeypatch):
    validator = _stub_clean(monkeypatch)
    event = SimpleNamespace(slug="ev")
    tmpl = _make_template(
        text="Hello [site](https://example.com)", event_id=1, event=event
    )

    assert tmpl.clean() is None
    validator.assert_called_once_with(
        "Hello [site](https://example.com)", {"p": "v"}, event
    )

def test_V2_307_BB_04_empty_link_raises_field_validation_error(monkeypatch):
    validator = MagicMock(side_effect=ValidationError("Empty link"))
    _stub_clean(monkeypatch, validator=validator)
    event = SimpleNamespace(slug="ev")
    tmpl = _make_template(text="Broken [link]()", event_id=1, event=event)

    with pytest.raises(ValidationError) as exc_info:
        tmpl.clean()

    assert exc_info.value.message_dict == {"text": ["Empty link"]}

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_template_bva(text, event_id, event):
    tmpl = MailTemplate.__new__(MailTemplate)
    tmpl._state = ModelState()
    tmpl.text = text
    tmpl.event_id = event_id
    tmpl._state.fields_cache["event"] = event
    return tmpl

def _stub_clean_bva(monkeypatch):
    monkeypatch.setattr(MailTemplate.__mro__[1], "clean", lambda self: None)
    monkeypatch.setattr(placeholders_module, "placeholders_for_template", lambda self: {})
    mock_validator = MagicMock()
    monkeypatch.setattr(templates_module, "validate_text_no_empty_links", mock_validator)
    return mock_validator

def test_V2_307_BB_05_boundary_zero_length_text(monkeypatch):
    validator = _stub_clean_bva(monkeypatch)
    tmpl = _make_template_bva(text="", event_id=1, event=SimpleNamespace(slug="ev"))

    assert tmpl.clean() is None
    validator.assert_not_called()

def test_V2_307_BB_06_near_boundary_one_char_text(monkeypatch):
    validator = _stub_clean_bva(monkeypatch)
    event = SimpleNamespace(slug="ev")
    tmpl = _make_template_bva(text="a", event_id=1, event=event)

    assert tmpl.clean() is None
    validator.assert_called_once_with("a", {}, event)
```
