# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-307` (`MailTemplate.clean`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/mail/models/templates.py` (dòng 102–116)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_307_MailTemplate_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-307-WB-01 | `START → 1 → 2 → EXIT` | L109→L110 (Đúng) |
| P2 | V2-307-WB-02 | `START → 1 → 3 → EXIT` | L109→L111 (Sai) |
| P3 | V2-307-WB-03 | `START → 1 → 3 → 4 → EXIT` | L109→L111 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-307-WB-01 | P1 | `test_V2_307_C2_branch_L109_true_skip_when_empty` | super_mock, validator = _stub_clean(monkeypatch); tmpl = _make_template(text='', event_id=1) | assert tmpl.clean() is None; super_mock.assert_called_once(); validator.assert_not_called() | L109→L110 (Đúng) | Pass |
| V2-307-WB-02 | P2 | `test_V2_307_C2_branch_L109_false_validate_ok` | super_mock, validator = _stub_clean(monkeypatch); event = SimpleNamespace(slug='ev'); tmpl = _make_template(text='Valid text', event_id=5, event=event) | assert tmpl.clean() is None; super_mock.assert_called_once(); validator.assert_called_once_with('Valid text', ['PH'], event) | L109→L111 (Sai) | Pass |
| V2-307-WB-03 | P3 | `test_V2_307_C2_branch_L115_except_validation_error` | validator = MagicMock(side_effect=ValidationError(['Bad link 1', 'Bad link 2'])); super_mock, _ = _stub_clean(monkeypatch, validator=validator); event = SimpleNamespace(slug='ev') (+2 thiết lập) | Ném ngoại lệ (pytest.raises(ValidationError)); super_mock.assert_called_once(); assert exc_info.value.message_dict == {'text': ['Bad link 1', 'Bad link 2']} | L109→L111 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_307_MailTemplate_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_307_MailTemplate_clean.py
# V2-307 (MailTemplate.clean) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import ValidationError
from django.db.models.base import ModelState

from pretalx.mail.domain import placeholders as placeholders_module
from pretalx.mail.models import templates as templates_module
from pretalx.mail.models.templates import MailTemplate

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
    super_mock = MagicMock()
    monkeypatch.setattr(MailTemplate.__mro__[1], "clean", super_mock)
    monkeypatch.setattr(
        placeholders_module, "placeholders_for_template", lambda self: ["PH"]
    )
    mock_validator = validator if validator is not None else MagicMock()
    monkeypatch.setattr(templates_module, "validate_text_no_empty_links", mock_validator)
    return super_mock, mock_validator


def test_V2_307_C2_branch_L109_true_skip_when_empty(monkeypatch):
    """Phủ nhánh L109->L110 (Đúng): not self.text hoặc not self.event_id."""
    super_mock, validator = _stub_clean(monkeypatch)
    tmpl = _make_template(text="", event_id=1)

    assert tmpl.clean() is None
    super_mock.assert_called_once()
    validator.assert_not_called()


def test_V2_307_C2_branch_L109_false_validate_ok(monkeypatch):
    """Phủ nhánh L109->L111 (Sai) không lỗi."""
    super_mock, validator = _stub_clean(monkeypatch)
    event = SimpleNamespace(slug="ev")
    tmpl = _make_template(text="Valid text", event_id=5, event=event)

    assert tmpl.clean() is None
    super_mock.assert_called_once()
    validator.assert_called_once_with("Valid text", ["PH"], event)


def test_V2_307_C2_branch_L115_except_validation_error(monkeypatch):
    """Phủ nhánh L109->L111 (Sai) và nhánh except ValidationError (L115->L116)."""
    validator = MagicMock(side_effect=ValidationError(["Bad link 1", "Bad link 2"]))
    super_mock, _ = _stub_clean(monkeypatch, validator=validator)
    event = SimpleNamespace(slug="ev")
    tmpl = _make_template(text="[x]()", event_id=5, event=event)

    with pytest.raises(ValidationError) as exc_info:
        tmpl.clean()

    super_mock.assert_called_once()
    assert exc_info.value.message_dict == {"text": ["Bad link 1", "Bad link 2"]}
```
