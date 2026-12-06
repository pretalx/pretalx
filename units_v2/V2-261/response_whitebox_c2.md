# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-261` (`BooleanFilter.selected_values`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/tables/filters.py` (dòng 395–398)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_261_BooleanFilter_selected_values.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-261-WB-01 | `START → 1 → 2 → EXIT` | L396→L397 (Đúng) |
| P2 | V2-261-WB-02 | `START → 1 → 3 → EXIT` | L396→L398 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-261-WB-01 | P1 | `test_V2_261_c2_value_is_none` | Gọi `test_V2_261_c2_value_is_none` | assert BooleanFilter.selected_values(SimpleNamespace(), None) == [EMPTY_VALUE] | L396→L397 (Đúng) | Pass |
| V2-261-WB-02 | P2 | `test_V2_261_c2_value_not_none_true_and_false` | fake = SimpleNamespace() | assert BooleanFilter.selected_values(fake, True) == ['true']; assert BooleanFilter.selected_values(fake, False) == ['false'] | L396→L398 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_261_BooleanFilter_selected_values.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_261_BooleanFilter_selected_values.py
# V2-261 (BooleanFilter.selected_values) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.tables.filters import BooleanFilter, EMPTY_VALUE


pytestmark = pytest.mark.unit


def test_V2_261_c2_value_is_none():
    assert BooleanFilter.selected_values(SimpleNamespace(), None) == [EMPTY_VALUE]


def test_V2_261_c2_value_not_none_true_and_false():
    fake = SimpleNamespace()
    assert BooleanFilter.selected_values(fake, True) == ["true"]
    assert BooleanFilter.selected_values(fake, False) == ["false"]
```
