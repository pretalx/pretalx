# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-372` (`update_unreleased_schedule_changes`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/schedule/domain/changes.py` (dòng 346–351)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_372_update_unreleased_schedule_changes.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-372-WB-01 | `START → 1 → 3 → EXIT` | L348→L351 (Sai) |
| P2 | V2-372-WB-02 | `START → 1 → 2 → 3 → EXIT` | L348→L349 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-372-WB-01 | P1 | `test_V2_372_C2_branch_L348_false_value_is_not_none` | inv_mock = MagicMock(); bool_mock = MagicMock(); event = SimpleNamespace(wip_schedule=SimpleNamespace(pk=3), cache=SimpleNamespace(set=Mag… (+1 thiết lập) | inv_mock.assert_not_called(); bool_mock.assert_not_called(); event.cache.set.assert_called_once_with('has_unreleased_schedule_changes', True, 86400) | L348→L351 (Sai) | Pass |
| V2-372-WB-02 | P2 | `test_V2_372_C2_branch_L348_true_value_is_none` | inv_mock = MagicMock(); bool_mock = MagicMock(return_value=False); event = SimpleNamespace(wip_schedule=SimpleNamespace(pk=2), cache=SimpleNamespace(set=Mag… (+1 thiết lập) | inv_mock.assert_called_once_with(event.wip_schedule); bool_mock.assert_called_once_with(event.wip_schedule); event.cache.set.assert_called_once_with('has_unreleased_schedule_changes', False, 86400) | L348→L349 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_372_update_unreleased_schedule_changes.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_372_update_unreleased_schedule_changes.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.schedule.domain import changes as changes_mod
from pretalx.schedule.domain.changes import update_unreleased_schedule_changes


def test_V2_372_C2_branch_L348_true_value_is_none(monkeypatch):
    """Phủ nhánh L348→L349 (Đúng): value is None."""
    inv_mock = MagicMock()
    bool_mock = MagicMock(return_value=False)
    monkeypatch.setattr(changes_mod, "invalidate_cached_schedule_changes", inv_mock)
    monkeypatch.setattr(changes_mod, "_get_boolean_changes", bool_mock)

    event = SimpleNamespace(
        wip_schedule=SimpleNamespace(pk=2),
        cache=SimpleNamespace(set=MagicMock()),
    )
    update_unreleased_schedule_changes(event)

    inv_mock.assert_called_once_with(event.wip_schedule)
    bool_mock.assert_called_once_with(event.wip_schedule)
    event.cache.set.assert_called_once_with("has_unreleased_schedule_changes", False, 86400)


def test_V2_372_C2_branch_L348_false_value_is_not_none(monkeypatch):
    """Phủ nhánh L348→L351 (Sai): value is not None."""
    inv_mock = MagicMock()
    bool_mock = MagicMock()
    monkeypatch.setattr(changes_mod, "invalidate_cached_schedule_changes", inv_mock)
    monkeypatch.setattr(changes_mod, "_get_boolean_changes", bool_mock)

    event = SimpleNamespace(
        wip_schedule=SimpleNamespace(pk=3),
        cache=SimpleNamespace(set=MagicMock()),
    )
    update_unreleased_schedule_changes(event, value=True)

    inv_mock.assert_not_called()
    bool_mock.assert_not_called()
    event.cache.set.assert_called_once_with("has_unreleased_schedule_changes", True, 86400)
```
