# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-275` (`CRUDView.get_reverse_kwargs`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/generic.py` (dòng 489–492)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_275_CRUDView_get_reverse_kwargs.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-275-WB-01 | `START → 1 → 2 → EXIT` | L490→L491 (Đúng) |
| P2 | V2-275-WB-02 | `START → 1 → 3 → EXIT` | L490→L492 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-275-WB-01 | P1 | `test_c2_branch_L490_L491_with_instance` | view = SimpleNamespace(lookup_field='pk'); instance = SimpleNamespace(pk=99) | assert CRUDView.get_reverse_kwargs(view, 'update', instance=instance) == {'pk': 99} | L490→L491 (Đúng) | Pass |
| V2-275-WB-02 | P2 | `test_c2_branch_L490_L492_without_instance` | view = SimpleNamespace(lookup_field='pk') | assert CRUDView.get_reverse_kwargs(view, 'list', instance=None) == {} | L490→L492 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_275_CRUDView_get_reverse_kwargs.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_275_CRUDView_get_reverse_kwargs.py
# V2-275 (CRUDView.get_reverse_kwargs) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.common.views.generic import CRUDView

pytestmark = pytest.mark.unit


def test_c2_branch_L490_L491_with_instance():
    view = SimpleNamespace(lookup_field="pk")
    instance = SimpleNamespace(pk=99)
    assert CRUDView.get_reverse_kwargs(view, "update", instance=instance) == {"pk": 99}


def test_c2_branch_L490_L492_without_instance():
    view = SimpleNamespace(lookup_field="pk")
    assert CRUDView.get_reverse_kwargs(view, "list", instance=None) == {}
```
