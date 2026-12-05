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
