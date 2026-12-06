# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-242` (`ReadOnlyFlag.clean`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/forms/mixins.py` (dòng 35–38)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_242_ReadOnlyFlag_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-242-WB-01 | `START → 1 → 2 → EXIT` | L36→L37 (Đúng) |
| P2 | V2-242-WB-02 | `START → 1 → 3 → EXIT` | L36→L38 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-242-WB-01 | P1 | `test_V2_242_C2_branch_L36_true_read_only` | form = _DummyForm(read_only=True); form.clean() | Ném ngoại lệ (pytest.raises(forms.ValidationError)); assert 'You are trying to change read-only data.' in str(exc_info.value) | L36→L37 (Đúng) | Pass |
| V2-242-WB-02 | P2 | `test_V2_242_C2_branch_L36_false_not_read_only` | form = _DummyForm(read_only=False) | assert form.clean() == {'cleaned': True} | L36→L38 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_242_ReadOnlyFlag_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_242_ReadOnlyFlag_clean.py
# V2-242 (ReadOnlyFlag.clean) — Bộ test Hộp trắng (C2)
import pytest
from django import forms

from pretalx.common.forms.mixins import ReadOnlyFlag

pytestmark = pytest.mark.unit


class _BaseForm:
    def __init__(self):
        self.fields = {}

    def clean(self):
        return {"cleaned": True}


class _DummyForm(ReadOnlyFlag, _BaseForm):
    pass


def test_V2_242_C2_branch_L36_true_read_only():
    """Nhánh L36→L37 (Đúng): self.read_only là True -> ném forms.ValidationError."""
    form = _DummyForm(read_only=True)
    with pytest.raises(forms.ValidationError) as exc_info:
        form.clean()
    assert "You are trying to change read-only data." in str(exc_info.value)


def test_V2_242_C2_branch_L36_false_not_read_only():
    """Nhánh L36→L38 (Sai): self.read_only là False -> trả về super().clean()."""
    form = _DummyForm(read_only=False)
    assert form.clean() == {"cleaned": True}
```
