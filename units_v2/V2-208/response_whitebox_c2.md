# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-208` (`is_public_and_versioned`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/agenda/views/widget.py` (dòng 55–62)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_208_is_public_and_versioned.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-208-WB-01 | `START → 1 → 2 → EXIT` | L57→L59 (Đúng) |
| P2 | V2-208-WB-02 | `START → 1 → 3 → EXIT` | L57→L62 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-208-WB-01 | P1 | `test_is_public_and_versioned_wip_branch` | vis = MagicMock(return_value=True); req = SimpleNamespace(GET={'v': 'wip'}, event=object()) | assert is_public_and_versioned(req, req.event) is False; vis.assert_not_called() | L57→L59 (Đúng) | Pass |
| V2-208-WB-02 | P2 | `test_is_public_and_versioned_non_wip_branch` | vis = MagicMock(side_effect=[True, False]); event1, event2 = (object(), object()) | assert is_public_and_versioned(SimpleNamespace(GET={}, event=event1), event1, '1.0') is True; assert is_public_and_versioned(SimpleNamespace(GET={}, event=event2), event2) is False; assert vis.call_count == 2 | L57→L62 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_208_is_public_and_versioned.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_208_is_public_and_versioned.py
# V2-208 (is_public_and_versioned) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest

from pretalx.agenda.views import widget as widget_views
from pretalx.agenda.views.widget import is_public_and_versioned

pytestmark = pytest.mark.unit


def test_is_public_and_versioned_wip_branch(monkeypatch):
    """Phủ nhánh L57->L59 (Đúng: version == 'wip')."""
    vis = MagicMock(return_value=True)
    monkeypatch.setattr(widget_views, "is_widget_visible", vis)
    req = SimpleNamespace(GET={"v": "wip"}, event=object())

    assert is_public_and_versioned(req, req.event) is False
    vis.assert_not_called()


def test_is_public_and_versioned_non_wip_branch(monkeypatch):
    """Phủ nhánh L57->L62 (Sai: version != 'wip')."""
    vis = MagicMock(side_effect=[True, False])
    monkeypatch.setattr(widget_views, "is_widget_visible", vis)
    event1, event2 = object(), object()

    assert is_public_and_versioned(SimpleNamespace(GET={}, event=event1), event1, "1.0") is True
    assert is_public_and_versioned(SimpleNamespace(GET={}, event=event2), event2) is False
    assert vis.call_count == 2
```
