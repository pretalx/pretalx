# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-202` (`ScheduleFeed.get_object`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/agenda/views/feed.py` (dòng 18–21)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_202_ScheduleFeed_get_object.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-202-WB-01 | `START → 1 → 2 → EXIT` | L19→L20 (Đúng) |
| P2 | V2-202-WB-02 | `START → 1 → 3 → EXIT` | L19→L21 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-202-WB-01 | P1 | `test_c2_no_perm_branch_true` | event = SimpleNamespace(slug='conf'); request = SimpleNamespace(event=event, user=SimpleNamespace(has_perm=MagicMock(return_val…; ScheduleFeed.get_object(SimpleNamespace(), request) | Ném ngoại lệ (pytest.raises(Http404)) | L19→L20 (Đúng) | Pass |
| V2-202-WB-02 | P2 | `test_c2_has_perm_branch_false` | event = SimpleNamespace(slug='conf'); request = SimpleNamespace(event=event, user=SimpleNamespace(has_perm=MagicMock(return_val… | assert ScheduleFeed.get_object(SimpleNamespace(), request) is event | L19→L21 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_202_ScheduleFeed_get_object.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_202_ScheduleFeed_get_object.py
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.http import Http404

from pretalx.agenda.views.feed import ScheduleFeed


def test_c2_no_perm_branch_true():
    """Phủ nhánh L19->L20 (Đúng: raise Http404)."""
    event = SimpleNamespace(slug="conf")
    request = SimpleNamespace(
        event=event,
        user=SimpleNamespace(has_perm=MagicMock(return_value=False)),
    )
    with pytest.raises(Http404):
        ScheduleFeed.get_object(SimpleNamespace(), request)


def test_c2_has_perm_branch_false():
    """Phủ nhánh L19->L21 (Sai: return request.event)."""
    event = SimpleNamespace(slug="conf")
    request = SimpleNamespace(
        event=event,
        user=SimpleNamespace(has_perm=MagicMock(return_value=True)),
    )
    assert ScheduleFeed.get_object(SimpleNamespace(), request) is event
```
