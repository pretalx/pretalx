# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-186` (`SpeakerInviteForm.clean`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 233–244)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_186_SpeakerInviteForm_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-186-WB-01 | `START → 1 → 2 → 3 → 2 → 6 → EXIT` | L236→L237 (lặp); L236→L244 (thoát vòng lặp); L237→L236 (Sai) |
| P2 | V2-186-WB-02 | `START → 1 → 2 → 3 → 4 → 2 → 6 → EXIT ; START → 1 → 2 → 3 → 4 → 5 → 2 → 6 → EXIT` | L236→L237 (lặp); L236→L244 (thoát vòng lặp); L237→L238 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-186-WB-01 | P1 | `test_V2_186_C2_01_falsy_values_skip_validation` | form, validator = _setup(monkeypatch, {}) | assert form.clean() == {}; validator.assert_not_called(); form.add_error.assert_not_called() | L236→L237 (lặp); L236→L244 (thoát vòng lặp); L237→L236 (Sai) | Pass |
| V2-186-WB-02 | P2 | `test_V2_186_C2_02_truthy_values_pass_and_raise_validation_error` | err = forms.ValidationError('bad text'); form, validator = _setup(monkeypatch, {'subject': 'Subj', 'text': 'Body'}, validate_side_…; result = form.clean() | assert result == {'subject': 'Subj', 'text': 'Body'}; assert validator.call_count == 2; form.add_error.assert_called_once_with('text', err) | L236→L237 (lặp); L236→L244 (thoát vòng lặp); L237→L238 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_186_SpeakerInviteForm_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_186_SpeakerInviteForm_clean.py
"""V2-186 · SpeakerInviteForm.clean — Bộ test Hộp trắng C2 (100% nhánh CFG)."""

from unittest.mock import MagicMock

from django import forms

from pretalx.person.interfaces.forms import profile as profile_mod
from pretalx.person.interfaces.forms.profile import SpeakerInviteForm


def _setup(monkeypatch, cleaned_data, validate_side_effect=None):
    form = SpeakerInviteForm.__new__(SpeakerInviteForm)
    form.template = "tpl"
    form.add_error = MagicMock()
    monkeypatch.setattr(forms.Form, "clean", lambda self: cleaned_data)
    monkeypatch.setattr(profile_mod, "placeholders_for_template", lambda tpl: ["p"])
    validator = MagicMock(side_effect=validate_side_effect)
    monkeypatch.setattr(profile_mod, "validate_invitation_text", validator)
    return form, validator


def test_V2_186_C2_01_falsy_values_skip_validation(monkeypatch):
    # Phủ L236->L237 (lặp), L237->L236 (Sai), L236->L244 (thoát vòng lặp)
    form, validator = _setup(monkeypatch, {})
    assert form.clean() == {}
    validator.assert_not_called()
    form.add_error.assert_not_called()


def test_V2_186_C2_02_truthy_values_pass_and_raise_validation_error(monkeypatch):
    # Phủ L237->L238 (Đúng), nhánh try thành công (subject) và nhánh except (text)
    err = forms.ValidationError("bad text")
    form, validator = _setup(
        monkeypatch,
        {"subject": "Subj", "text": "Body"},
        validate_side_effect=[None, err],
    )
    result = form.clean()
    assert result == {"subject": "Subj", "text": "Body"}
    assert validator.call_count == 2
    form.add_error.assert_called_once_with("text", err)
```
