# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-136` (`ScheduleViewSet.get_queryset`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/views/schedule.py` (dòng 98–106)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_136_ScheduleViewSet_get_queryset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-136-WB-01 | `START → 1 → 2 → EXIT` | L99→L100 (Đúng) |
| P2 | V2-136-WB-02 | `START → 1 → 3 → 4 → EXIT` | L99→L101 (Sai); L104→L105 (Đúng) |
| P3 | V2-136-WB-03 | `START → 1 → 3 → 5 → EXIT` | L99→L101 (Sai); L104→L106 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-136-WB-01 | P1 | `test_V2_136_C2_branch_L99_true_no_event` | view = SimpleNamespace(event=None, queryset='base_qs') | assert ScheduleViewSet.get_queryset(view) == 'base_qs' | L99→L100 (Đúng) | Pass |
| V2-136-WB-02 | P2 | `test_V2_136_C2_branch_L99_false_L104_true` | schedules = SimpleNamespace(all=MagicMock(return_value='all_qs'), filter=MagicMock()); event = SimpleNamespace(current_schedule=SimpleNamespace(pk=1), schedules=schedules); view = SimpleNamespace(event=event, queryset='… | assert ScheduleViewSet.get_queryset(view) == 'all_qs' | L99→L101 (Sai); L104→L105 (Đúng) | Pass |
| V2-136-WB-03 | P3 | `test_V2_136_C2_branch_L99_false_L104_false` | schedules = SimpleNamespace(all=MagicMock(), filter=MagicMock(return_value='filtered_qs')); event = SimpleNamespace(current_schedule=None, schedules=schedules); view = SimpleNamespace(event=event, queryset='base_qs', re… | assert ScheduleViewSet.get_queryset(view) == 'filtered_qs'; schedules.filter.assert_called_once_with(pk=None) | L99→L101 (Sai); L104→L106 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_136_ScheduleViewSet_get_queryset.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_136_ScheduleViewSet_get_queryset.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.api.views.schedule import ScheduleViewSet


def test_V2_136_C2_branch_L99_true_no_event():
    """Phủ nhánh L99->L100 (if not self.event: Đúng)."""
    view = SimpleNamespace(event=None, queryset="base_qs")
    assert ScheduleViewSet.get_queryset(view) == "base_qs"


def test_V2_136_C2_branch_L99_false_L104_true():
    """Phủ nhánh L99->L101 (Sai) và L104->L105 (if has_perm: Đúng)."""
    schedules = SimpleNamespace(all=MagicMock(return_value="all_qs"), filter=MagicMock())
    event = SimpleNamespace(current_schedule=SimpleNamespace(pk=1), schedules=schedules)
    view = SimpleNamespace(
        event=event,
        queryset="base_qs",
        request=SimpleNamespace(user=SimpleNamespace(has_perm=MagicMock(return_value=True))),
    )
    assert ScheduleViewSet.get_queryset(view) == "all_qs"


def test_V2_136_C2_branch_L99_false_L104_false():
    """Phủ nhánh L99->L101 (Sai) và L104->L106 (if has_perm: Sai)."""
    schedules = SimpleNamespace(all=MagicMock(), filter=MagicMock(return_value="filtered_qs"))
    event = SimpleNamespace(current_schedule=None, schedules=schedules)
    view = SimpleNamespace(
        event=event,
        queryset="base_qs",
        request=SimpleNamespace(user=SimpleNamespace(has_perm=MagicMock(return_value=False))),
    )
    assert ScheduleViewSet.get_queryset(view) == "filtered_qs"
    schedules.filter.assert_called_once_with(pk=None)
```
