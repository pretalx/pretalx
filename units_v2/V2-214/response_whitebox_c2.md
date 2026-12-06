# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-214` (`RoomOrgaSerializer.update`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/serializers/room.py` (dòng 51–58)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_214_RoomOrgaSerializer_update.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-214-WB-01 | `START → 1 → 2 → 3 → EXIT` | L54→L55 (Đúng) |
| P2 | V2-214-WB-02 | `START → 1 → 3 → EXIT` | L54→L58 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-214-WB-01 | P1 | `test_V2_214_C2_branch_L54_true_availabilities_not_none` | event = SimpleNamespace(slug='conf'); instance = SimpleNamespace(pk=1); updated = SimpleNamespace(pk=1) (+6 thiết lập) | assert result is updated; super_update.assert_called_once_with(instance, {'name': 'A'}); replace_mock.assert_called_once_with(event=event, instance=updated, availabilities_data=avail_data) | L54→L55 (Đúng) | Pass |
| V2-214-WB-02 | P2 | `test_V2_214_C2_branch_L54_false_availabilities_is_none` | event = SimpleNamespace(slug='conf'); instance = SimpleNamespace(pk=2); updated = SimpleNamespace(pk=2) (+5 thiết lập) | assert result is updated; super_update.assert_called_once_with(instance, {'name': 'B'}); replace_mock.assert_not_called() | L54→L58 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_214_RoomOrgaSerializer_update.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_214_RoomOrgaSerializer_update.py
# V2-214 (RoomOrgaSerializer.update) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.api.serializers import room as room_module
from pretalx.api.serializers.room import RoomOrgaSerializer, RoomSerializer

pytestmark = pytest.mark.unit


def test_V2_214_C2_branch_L54_true_availabilities_not_none(monkeypatch):
    event = SimpleNamespace(slug="conf")
    instance = SimpleNamespace(pk=1)
    updated = SimpleNamespace(pk=1)
    avail_data = [{"start": "10:00", "end": "12:00"}]

    super_update = MagicMock(return_value=updated)
    replace_mock = MagicMock()
    monkeypatch.setattr(RoomSerializer, "update", super_update)
    monkeypatch.setattr(room_module, "replace_from_serializer_data", replace_mock)

    serializer = RoomOrgaSerializer.__new__(RoomOrgaSerializer)
    serializer.event = event

    result = serializer.update(instance, {"name": "A", "availabilities": avail_data})

    assert result is updated
    super_update.assert_called_once_with(instance, {"name": "A"})
    replace_mock.assert_called_once_with(
        event=event, instance=updated, availabilities_data=avail_data
    )


def test_V2_214_C2_branch_L54_false_availabilities_is_none(monkeypatch):
    event = SimpleNamespace(slug="conf")
    instance = SimpleNamespace(pk=2)
    updated = SimpleNamespace(pk=2)

    super_update = MagicMock(return_value=updated)
    replace_mock = MagicMock()
    monkeypatch.setattr(RoomSerializer, "update", super_update)
    monkeypatch.setattr(room_module, "replace_from_serializer_data", replace_mock)

    serializer = RoomOrgaSerializer.__new__(RoomOrgaSerializer)
    serializer.event = event

    result = serializer.update(instance, {"name": "B", "availabilities": None})

    assert result is updated
    super_update.assert_called_once_with(instance, {"name": "B"})
    replace_mock.assert_not_called()
```
