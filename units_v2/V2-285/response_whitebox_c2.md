# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-285` (`LargeResultSetPage.end_index`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/pagination.py` (dòng 28–31)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_285_LargeResultSetPage_end_index.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-285-WB-01 | `START → 1 → 2 → EXIT` | L29→L30 (Đúng) |
| P2 | V2-285-WB-02 | `START → 1 → 3 → EXIT` | L29→L31 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-285-WB-01 | P1 | `test_c2_branch_empty_object_list` | page = SimpleNamespace(object_list=[], start_index=lambda: 1) | assert LargeResultSetPage.end_index(page) == 0 | L29→L30 (Đúng) | Pass |
| V2-285-WB-02 | P2 | `test_c2_branch_non_empty_object_list` | page = SimpleNamespace(object_list=[1, 2, 3, 4], start_index=lambda: 5) | assert LargeResultSetPage.end_index(page) == 8 | L29→L31 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_285_LargeResultSetPage_end_index.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_285_LargeResultSetPage_end_index.py
# V2-285 (LargeResultSetPage.end_index) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from pretalx.common.views.pagination import LargeResultSetPage

pytestmark = pytest.mark.unit


def test_c2_branch_empty_object_list():
    # Phủ nhánh L29→L30 (Đúng)
    page = SimpleNamespace(object_list=[], start_index=lambda: 1)
    assert LargeResultSetPage.end_index(page) == 0


def test_c2_branch_non_empty_object_list():
    # Phủ nhánh L29→L31 (Sai)
    page = SimpleNamespace(object_list=[1, 2, 3, 4], start_index=lambda: 5)
    assert LargeResultSetPage.end_index(page) == 8
```
