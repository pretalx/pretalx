# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-375` (`Room.clean`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/schedule/models/room.py` (dòng 122–125)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_375_Room_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-375-WB-01 | `START → 1 → EXIT` | L124→thoát hàm (Sai) |
| P2 | V2-375-WB-02 | `START → 1 → 2 → EXIT` | L124→L125 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-375-WB-01 | P1 | `test_V2_375_C2_branch_L124_false_returns_none` | Gọi `test_V2_375_C2_branch_L124_false_returns_none` | assert room.clean() is None | L124→thoát hàm (Sai) | Pass |
| V2-375-WB-02 | P2 | `test_V2_375_C2_branch_L124_true_raises_validation_error` | room, super_clean = _make_room(monkeypatch, hidden=True, pk=10, is_in_use=True); room.clean() | Ném ngoại lệ (pytest.raises(ValidationError)); super_clean.assert_called_once_with(); assert exc_info.value.message_dict == {'hidden': [str(ROOM_IN_USE_ERROR)]} | L124→L125 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_375_Room_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_375_Room_clean.py
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import ValidationError
from django.db import models

from pretalx.schedule.models.room import ROOM_IN_USE_ERROR, Room


def _make_room(monkeypatch, hidden, pk, is_in_use):
    super_clean = MagicMock()
    monkeypatch.setattr(models.Model, "clean", super_clean)
    monkeypatch.setattr(Room, "is_in_use", property(lambda self: is_in_use))
    room = object.__new__(Room)
    room.hidden = hidden
    room.id = pk
    return room, super_clean


def test_V2_375_C2_branch_L124_true_raises_validation_error(monkeypatch):
    """Phủ nhánh L124→L125 (Đúng): hidden=True, pk truthy, is_in_use=True."""
    room, super_clean = _make_room(monkeypatch, hidden=True, pk=10, is_in_use=True)

    with pytest.raises(ValidationError) as exc_info:
        room.clean()

    super_clean.assert_called_once_with()
    assert exc_info.value.message_dict == {"hidden": [str(ROOM_IN_USE_ERROR)]}


def test_V2_375_C2_branch_L124_false_returns_none(monkeypatch):
    """Phủ nhánh L124→thoát hàm (Sai): ít nhất một điều kiện sai."""
    for hidden, pk, is_in_use in [
        (False, 10, True),
        (True, None, True),
        (True, 10, False),
    ]:
        room, super_clean = _make_room(monkeypatch, hidden=hidden, pk=pk, is_in_use=is_in_use)
        assert room.clean() is None
        super_clean.assert_called_once_with()
```
