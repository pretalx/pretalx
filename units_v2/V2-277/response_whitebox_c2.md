# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-277` (`CRUDView.get_generic_title`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/generic.py` (dòng 500–503)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_277_CRUDView_get_generic_title.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-277-WB-01 | `START → 1 → 2 → EXIT` | L501→L502 (Đúng) |
| P2 | V2-277-WB-02 | `START → 1 → 3 → EXIT` | L501→L503 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-277-WB-01 | P1 | `test_c2_branch_L501_L502_with_instance` | view = SimpleNamespace(model=SimpleNamespace(_meta=SimpleNamespace(object_name='Speaker')… | assert CRUDView.get_generic_title(view, instance='Alice') == 'Alice' | L501→L502 (Đúng) | Pass |
| V2-277-WB-02 | P2 | `test_c2_branch_L501_L503_without_instance` | view = SimpleNamespace(model=SimpleNamespace(_meta=SimpleNamespace(object_name='Speaker')… | assert CRUDView.get_generic_title(view, instance=None) == 'Speaker' | L501→L503 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_277_CRUDView_get_generic_title.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_277_CRUDView_get_generic_title.py
# V2-277 (CRUDView.get_generic_title) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.common.views.generic import CRUDView

pytestmark = pytest.mark.unit


def test_c2_branch_L501_L502_with_instance():
    view = SimpleNamespace(
        model=SimpleNamespace(_meta=SimpleNamespace(object_name="Speaker"))
    )
    assert CRUDView.get_generic_title(view, instance="Alice") == "Alice"


def test_c2_branch_L501_L503_without_instance():
    view = SimpleNamespace(
        model=SimpleNamespace(_meta=SimpleNamespace(object_name="Speaker"))
    )
    assert CRUDView.get_generic_title(view, instance=None) == "Speaker"
```
