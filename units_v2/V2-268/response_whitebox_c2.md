# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-268` (`form_field_choices`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/templatetags/history.py` (dòng 33–38)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_268_form_field_choices.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-268-WB-01 | `START → 1 → 2 → EXIT` | L34→L37 (Đúng) |
| P2 | V2-268-WB-02 | `START → 1 → 3 → EXIT` | L34→L38 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-268-WB-01 | P1 | `test_V2_268_c2_non_choice_or_model_choice_branch` | Gọi `test_V2_268_c2_non_choice_or_model_choice_branch` | assert form_field_choices(forms.CharField()) == {}; assert form_field_choices(forms.ModelChoiceField(queryset=None)) == {} | L34→L37 (Đúng) | Pass |
| V2-268-WB-02 | P2 | `test_V2_268_c2_choice_field_branch` | field = forms.ChoiceField(choices=[('1', 'One'), ('2', 'Two')]) | assert form_field_choices(field) == {'1': 'One', '2': 'Two'} | L34→L38 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_268_form_field_choices.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_268_form_field_choices.py
# V2-268 (form_field_choices) — Bộ test Hộp trắng (C2)
from django import forms
import pytest
from pretalx.common.templatetags.history import form_field_choices


pytestmark = pytest.mark.unit


def test_V2_268_c2_non_choice_or_model_choice_branch():
    assert form_field_choices(forms.CharField()) == {}
    assert form_field_choices(forms.ModelChoiceField(queryset=None)) == {}


def test_V2_268_c2_choice_field_branch():
    field = forms.ChoiceField(choices=[("1", "One"), ("2", "Two")])
    assert form_field_choices(field) == {"1": "One", "2": "Two"}
```
