# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-276` (`CRUDView.reverse`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/generic.py` (dòng 494–498)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_276_CRUDView_reverse.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-276-WB-01 | `START → 1 → 2 → 3 → EXIT` | L496→L497 (Đúng) |
| P2 | V2-276-WB-02 | `START → 1 → 3 → EXIT` | L496→L498 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-276-WB-01 | P1 | `test_c2_branch_L496_L497_with_namespace` | calls = []; obj = SimpleNamespace(pk=3); view = SimpleNamespace(url_name='item', namespace='orga', get_reverse_kwargs=MagicMock(re… | assert CRUDView.reverse(view, 'edit', instance=obj) == '/ns/url'; assert calls == [('orga:item.edit', {'pk': 3})]; view.get_reverse_kwargs.assert_called_once_with('edit', obj) | L496→L497 (Đúng) | Pass |
| V2-276-WB-02 | P2 | `test_c2_branch_L496_L498_without_namespace` | calls = []; view = SimpleNamespace(url_name='item', namespace=None, get_reverse_kwargs=MagicMock(retu… | assert CRUDView.reverse(view, 'list') == '/plain/url'; assert calls == [('item.list', {})]; view.get_reverse_kwargs.assert_called_once_with('list', None) | L496→L498 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_276_CRUDView_reverse.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_276_CRUDView_reverse.py
# V2-276 (CRUDView.reverse) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.common.views import generic as generic_module
from pretalx.common.views.generic import CRUDView

pytestmark = pytest.mark.unit


def test_c2_branch_L496_L497_with_namespace(monkeypatch):
    calls = []
    monkeypatch.setattr(
        generic_module,
        "reverse",
        lambda name, kwargs=None: (calls.append((name, kwargs)) or "/ns/url"),
    )
    obj = SimpleNamespace(pk=3)
    view = SimpleNamespace(
        url_name="item",
        namespace="orga",
        get_reverse_kwargs=MagicMock(return_value={"pk": 3}),
    )

    assert CRUDView.reverse(view, "edit", instance=obj) == "/ns/url"
    assert calls == [("orga:item.edit", {"pk": 3})]
    view.get_reverse_kwargs.assert_called_once_with("edit", obj)


def test_c2_branch_L496_L498_without_namespace(monkeypatch):
    calls = []
    monkeypatch.setattr(
        generic_module,
        "reverse",
        lambda name, kwargs=None: (calls.append((name, kwargs)) or "/plain/url"),
    )
    view = SimpleNamespace(
        url_name="item",
        namespace=None,
        get_reverse_kwargs=MagicMock(return_value={}),
    )

    assert CRUDView.reverse(view, "list") == "/plain/url"
    assert calls == [("item.list", {})]
    view.get_reverse_kwargs.assert_called_once_with("list", None)
```
