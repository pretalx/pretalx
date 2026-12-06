# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-286` (`activate_event`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/domain/event.py` (dòng 452–465)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_286_activate_event.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-286-WB-01 | `START → 1 → 2 → EXIT` | L460→L461 (Đúng) |
| P2 | V2-286-WB-02 | `START → 1 → 3 → EXIT` | L460→L462 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-286-WB-01 | P1 | `test_c2_branch_exceptions_truthy` | event = SimpleNamespace(is_public=False, save=MagicMock(), log_action=MagicMock()); user = SimpleNamespace() | assert activate_event(event, user=user) == (['blocked'], []); assert event.is_public is False; event.save.assert_not_called() (+1 assert) | L460→L461 (Đúng) | Pass |
| V2-286-WB-02 | P2 | `test_c2_branch_exceptions_falsy` | event = SimpleNamespace(is_public=False, save=MagicMock(), log_action=MagicMock()); user = SimpleNamespace() | assert activate_event(event, user=user) == ([], ['ok']); assert event.is_public is True; event.save.assert_called_once_with() (+1 assert) | L460→L462 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_286_activate_event.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_286_activate_event.py
# V2-286 (activate_event) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
import pretalx.event.domain.event as event_domain
from pretalx.event.domain.event import activate_event

pytestmark = pytest.mark.unit


def test_c2_branch_exceptions_truthy(monkeypatch):
    # Phủ nhánh L460→L461 (Đúng)
    monkeypatch.setattr(
        event_domain, "activation_blockers", lambda ev, check=False, request=None: (["blocked"], ["m"])
    )
    event = SimpleNamespace(is_public=False, save=MagicMock(), log_action=MagicMock())
    user = SimpleNamespace()

    assert activate_event(event, user=user) == (["blocked"], [])
    assert event.is_public is False
    event.save.assert_not_called()
    event.log_action.assert_not_called()


def test_c2_branch_exceptions_falsy(monkeypatch):
    # Phủ nhánh L460→L462 (Sai)
    monkeypatch.setattr(
        event_domain, "activation_blockers", lambda ev, check=False, request=None: ([], ["ok"])
    )
    event = SimpleNamespace(is_public=False, save=MagicMock(), log_action=MagicMock())
    user = SimpleNamespace()

    assert activate_event(event, user=user) == ([], ["ok"])
    assert event.is_public is True
    event.save.assert_called_once_with()
    event.log_action.assert_called_once_with(
        "pretalx.event.activate", person=user, orga=True, data={}
    )
```
