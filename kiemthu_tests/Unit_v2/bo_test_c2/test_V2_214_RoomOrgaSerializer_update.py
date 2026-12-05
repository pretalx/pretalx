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
