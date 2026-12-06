# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-239` (`CssField.bound_data`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/forms/fields.py` (dòng 244–248)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_239_CssField_bound_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-239-WB-01 | `START → 1 → 2 → EXIT` | L245→L246 (Đúng) |
| P2 | V2-239-WB-02 | `START → 1 → 3 → EXIT` | L245→L247 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-239-WB-01 | P1 | `test_V2_239_C2_branch_L245_true_disabled` | called = []; field = SimpleNamespace(disabled=True, _unpack=lambda d: called.append(d) or (None, '')) | assert CssField.bound_data(field, ['u', 't'], 'initial_val') == 'initial_val'; assert called == [] | L245→L246 (Đúng) | Pass |
| V2-239-WB-02 | P2 | `test_V2_239_C2_branch_L245_false_enabled` | received = []; field = SimpleNamespace(disabled=False, _unpack=fake_unpack); res = CssField.bound_data(field, 'raw_data', 'initial_val') | assert received == ['raw_data']; assert res == ['initial_val', 'h1 { color: blue; }'] | L245→L247 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_239_CssField_bound_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_239_CssField_bound_data.py
# V2-239 (CssField.bound_data) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest

from pretalx.common.forms.fields import CssField

pytestmark = pytest.mark.unit


def test_V2_239_C2_branch_L245_true_disabled():
    """Nhánh L245→L246 (Đúng): self.disabled là True -> trả về initial."""
    called = []
    field = SimpleNamespace(
        disabled=True,
        _unpack=lambda d: called.append(d) or (None, ""),
    )
    assert CssField.bound_data(field, ["u", "t"], "initial_val") == "initial_val"
    assert called == []


def test_V2_239_C2_branch_L245_false_enabled():
    """Nhánh L245→L247 (Sai): self.disabled là False -> gọi _unpack và trả về [initial, text]."""
    received = []

    def fake_unpack(d):
        received.append(d)
        return ("file_obj", "h1 { color: blue; }")

    field = SimpleNamespace(disabled=False, _unpack=fake_unpack)
    res = CssField.bound_data(field, "raw_data", "initial_val")
    assert received == ["raw_data"]
    assert res == ["initial_val", "h1 { color: blue; }"]
```
