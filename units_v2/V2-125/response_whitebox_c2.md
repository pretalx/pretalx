# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-125` (`copy_slot`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/schedule/domain/slot.py` (dòng 66–75)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_125_copy_slot.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-125-WB-01 | `START → 1 → 2 → 6 → 8 → EXIT` | L69→L73 (thoát vòng lặp); L73→L75 (Sai) |
| P2 | V2-125-WB-02 | `START → 1 → 2 → 3 → 4 → 2 → 6 → 7 → 8 → EXIT ; START → 1 → 2 → 3 → 5 → 2 → 6 → 7 → 8 → EXIT` | L69→L70 (lặp); L69→L73 (thoát vòng lặp); L70→L71 (Đúng); L70→L72 (Sai); L73→L74 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-125-WB-01 | P1 | `test_c2_zero_fields_no_save` | target = SimpleNamespace(id=2); src = SimpleNamespace(_meta=SimpleNamespace(fields=[])); new_slot = copy_slot(src, schedule=target, save=False) | assert new_slot.schedule is target; assert new_slot.saved == 0 | L69→L73 (thoát vòng lặp); L73→L75 (Sai) | Pass |
| V2-125-WB-02 | P2 | `test_c2_skip_id_and_schedule_and_copy_regular_fields_with_save` | target = SimpleNamespace(id=2); src = SimpleNamespace(id=1, schedule=SimpleNamespace(id=1), room_id=4, description='talk'…; new_slot = copy_slot(src, schedule=target, save=True) | assert not hasattr(new_slot, 'id'); assert new_slot.schedule is target; assert new_slot.room_id == 4 (+2 assert) | L69→L70 (lặp); L69→L73 (thoát vòng lặp); L70→L71 (Đúng); L70→L72 (Sai); L73→L74 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_125_copy_slot.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_125_copy_slot.py
# V2-125 (copy_slot) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest

from pretalx.schedule.domain import slot as slot_module
from pretalx.schedule.domain.slot import copy_slot

pytestmark = pytest.mark.unit


class _FakeTalkSlot:
    def __init__(self, schedule=None):
        self.schedule = schedule
        self.saved = 0

    def save(self):
        self.saved += 1


def _field(name, attname=None):
    return SimpleNamespace(name=name, attname=attname or name)


def test_c2_zero_fields_no_save(monkeypatch):
    """Phủ nhánh L69→L73 (thoát vòng lặp ngay, 0 lần) và L73→L75 (save=False)."""
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(id=2)
    src = SimpleNamespace(_meta=SimpleNamespace(fields=[]))
    new_slot = copy_slot(src, schedule=target, save=False)
    assert new_slot.schedule is target
    assert new_slot.saved == 0


def test_c2_skip_id_and_schedule_and_copy_regular_fields_with_save(monkeypatch):
    """Phủ nhánh L69→L70 (lặp >= 2 lần), L70→L71 (Đúng), L70→L72 (Sai), L73→L74 (save=True)."""
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(id=2)
    src = SimpleNamespace(
        id=1,
        schedule=SimpleNamespace(id=1),
        room_id=4,
        description="talk",
        _meta=SimpleNamespace(
            fields=[
                _field("id"),
                _field("schedule"),
                _field("room", "room_id"),
                _field("description"),
            ]
        ),
    )
    new_slot = copy_slot(src, schedule=target, save=True)
    assert not hasattr(new_slot, "id")
    assert new_slot.schedule is target
    assert new_slot.room_id == 4
    assert new_slot.description == "talk"
    assert new_slot.saved == 1
```
