"""V2-214 (RoomOrgaSerializer.update) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `validated_data`, `instance` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-214 (RoomOrgaSerializer.update) — Bộ test Phân hoạch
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
