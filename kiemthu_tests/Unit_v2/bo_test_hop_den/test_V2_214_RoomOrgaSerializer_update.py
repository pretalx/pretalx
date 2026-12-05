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
