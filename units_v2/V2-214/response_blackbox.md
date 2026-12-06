# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-214` (`RoomOrgaSerializer.update`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/serializers/room.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_214_RoomOrgaSerializer_update.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Validated_data | P1: không có khóa "availabilities" hoặc "availabilities": None; P2: có "availabilities" là danh sách có phần tử; P3: có "availabilities": [] (rỗng nhưng khác None) | — |
| Instance | P1: đối tượng Room hợp lệ | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-214-BB-01` | Phân hoạch | validated_data: P1; instance: P1 | Stub super().update và replace_from_serializer_data | serializer.update(room_obj, {"name": "Main Hall"}) | Gọi super().update(room_obj, {"name": "Main Hall"}), không gọi replace_from_serializer_data, trả về updated_room | Đúng như kết quả mong đợi | **Pass** |
| `V2-214-BB-02` | Phân hoạch | validated_data: P2; instance: P1 | Stub super().update và replace_from_serializer_data | serializer.update(room_obj, {"name": "Main Hall", "availabilities": [{"start": "09:00"}]}) | Tách "availabilities", gọi super().update(room_obj, {"name": "Main Hall"}), gọi replace_from_serializer_data(event=event, instance=updated_room, availabilities_data=[{"start": "09:00"}]), trả về updated_room | Đúng như kết quả mong đợi | **Pass** |
| `V2-214-BB-03` | Phân hoạch | validated_data: P3; instance: P1 | Stub super().update và replace_from_serializer_data | serializer.update(room_obj, {"availabilities": []}) | Gọi super().update(room_obj, {}) và vẫn gọi replace_from_serializer_data(event=event, instance=updated_room, availabilities_data=[]), trả về updated_room | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_214_RoomOrgaSerializer_update.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_214_RoomOrgaSerializer_update.py
"""V2-214 (RoomOrgaSerializer.update) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): validated_data, instance
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.api.serializers import room as room_module

from pretalx.api.serializers.room import RoomOrgaSerializer, RoomSerializer

pytestmark = pytest.mark.unit

def _make_serializer(event):
    serializer = RoomOrgaSerializer.__new__(RoomOrgaSerializer)
    serializer.event = event
    return serializer

def test_V2_214_BB_01(monkeypatch):
    event = SimpleNamespace(slug="conf")
    room_obj = SimpleNamespace(pk=1)
    updated_room = SimpleNamespace(pk=1, name="Main Hall")

    super_update = MagicMock(return_value=updated_room)
    replace_mock = MagicMock()
    monkeypatch.setattr(RoomSerializer, "update", super_update)
    monkeypatch.setattr(room_module, "replace_from_serializer_data", replace_mock)

    serializer = _make_serializer(event)
    result = serializer.update(room_obj, {"name": "Main Hall"})

    assert result is updated_room
    super_update.assert_called_once_with(room_obj, {"name": "Main Hall"})
    replace_mock.assert_not_called()

def test_V2_214_BB_02(monkeypatch):
    event = SimpleNamespace(slug="conf")
    room_obj = SimpleNamespace(pk=1)
    updated_room = SimpleNamespace(pk=1, name="Main Hall")
    availabilities = [{"start": "09:00"}]

    super_update = MagicMock(return_value=updated_room)
    replace_mock = MagicMock()
    monkeypatch.setattr(RoomSerializer, "update", super_update)
    monkeypatch.setattr(room_module, "replace_from_serializer_data", replace_mock)

    serializer = _make_serializer(event)
    result = serializer.update(
        room_obj, {"name": "Main Hall", "availabilities": availabilities}
    )

    assert result is updated_room
    super_update.assert_called_once_with(room_obj, {"name": "Main Hall"})
    replace_mock.assert_called_once_with(
        event=event, instance=updated_room, availabilities_data=availabilities
    )

def test_V2_214_BB_03(monkeypatch):
    event = SimpleNamespace(slug="conf")
    room_obj = SimpleNamespace(pk=1)
    updated_room = SimpleNamespace(pk=1)

    super_update = MagicMock(return_value=updated_room)
    replace_mock = MagicMock()
    monkeypatch.setattr(RoomSerializer, "update", super_update)
    monkeypatch.setattr(room_module, "replace_from_serializer_data", replace_mock)

    serializer = _make_serializer(event)
    result = serializer.update(room_obj, {"availabilities": []})

    assert result is updated_room
    super_update.assert_called_once_with(room_obj, {})
    replace_mock.assert_called_once_with(
        event=event, instance=updated_room, availabilities_data=[]
    )
```
