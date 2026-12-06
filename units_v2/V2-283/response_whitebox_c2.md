# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-283` (`OrderActionMixin.order_handler`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/mixins.py` (dòng 483–487)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_283_OrderActionMixin_order_handler.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-283-WB-01 | `START → 1 → 3 → EXIT` | L485→L487 (Sai) |
| P2 | V2-283-WB-02 | `START → 1 → 2 → 3 → EXIT` | L485→L486 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-283-WB-01 | P1 | `test_c2_branch_order_falsy` | reorder = MagicMock(); resp = object(); view = SimpleNamespace(get_queryset=MagicMock(), list=MagicMock(return_value=resp)) (+1 thiết lập) | assert OrderActionMixin.order_handler(view, req) is resp; reorder.assert_not_called() | L485→L487 (Sai) | Pass |
| V2-283-WB-02 | P2 | `test_c2_branch_order_truthy` | reorder = MagicMock(); qs = object(); resp = object() (+2 thiết lập) | assert OrderActionMixin.order_handler(view, req) is resp; reorder.assert_called_once_with(qs, ['10', '20']) | L485→L486 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_283_OrderActionMixin_order_handler.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_283_OrderActionMixin_order_handler.py
# V2-283 (OrderActionMixin.order_handler) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
import pretalx.common.views.mixins as mixins_mod
from pretalx.common.views.mixins import OrderActionMixin

pytestmark = pytest.mark.unit


def test_c2_branch_order_truthy(monkeypatch):
    # Phủ nhánh L485→L486 (Đúng)
    reorder = MagicMock()
    monkeypatch.setattr(mixins_mod, "reorder_queryset", reorder)

    qs = object()
    resp = object()
    view = SimpleNamespace(get_queryset=lambda: qs, list=MagicMock(return_value=resp))
    req = SimpleNamespace(POST={"order": "10,20"})

    assert OrderActionMixin.order_handler(view, req) is resp
    reorder.assert_called_once_with(qs, ["10", "20"])


def test_c2_branch_order_falsy(monkeypatch):
    # Phủ nhánh L485→L487 (Sai)
    reorder = MagicMock()
    monkeypatch.setattr(mixins_mod, "reorder_queryset", reorder)

    resp = object()
    view = SimpleNamespace(get_queryset=MagicMock(), list=MagicMock(return_value=resp))
    req = SimpleNamespace(POST={})

    assert OrderActionMixin.order_handler(view, req) is resp
    reorder.assert_not_called()
```
