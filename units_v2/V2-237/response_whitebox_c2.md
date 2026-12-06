# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-237` (`CssField.clean`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/forms/fields.py` (dòng 214–220)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_237_CssField_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-237-WB-01 | `START → 1 → 2 → 3 → EXIT ; START → 1 → 3 → EXIT` | L217→L218 (Đúng); L217→L220 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-237-WB-01 | P1 | `test_css_field_clean_runs_tail_validation_only_when_empty` | field = CssField(required=False); validate_calls = []; run_calls = [] (+4 thiết lập) | assert result_empty is None; assert validate_calls == [None]; assert run_calls == [None] (+3 assert) | L217→L218 (Đúng); L217→L220 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_237_CssField_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_237_CssField_clean.py
# U325 (CssField.clean) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from pretalx.common.forms import fields as common_fields
from pretalx.common.forms.fields import (
    AvailabilitiesField,
    CssField,
    DateTimeField,
    ImageField,
    ProfilePictureField,
)


pytestmark = pytest.mark.unit


def test_css_field_clean_runs_tail_validation_only_when_empty(monkeypatch):
    field = CssField(required=False)
    validate_calls = []
    run_calls = []
    monkeypatch.setattr(field, "validate", lambda val: validate_calls.append(val))
    monkeypatch.setattr(field, "run_validators", lambda val: run_calls.append(val))

    result_empty = field.clean([])
    assert result_empty is None
    assert validate_calls == [None]
    assert run_calls == [None]

    validate_calls.clear()
    run_calls.clear()
    result_text = field.clean([None, "body { color: red; }"])
    assert result_text is not None
    # super().clean() already validates non-empty values; tail must not run again
    assert len(validate_calls) == 1
    assert len(run_calls) == 1
```
