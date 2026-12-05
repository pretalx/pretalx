"""V2-375 (Room.clean) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.hidden`, `self.pk`, `self.is_in_use` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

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


def test_V2_375_BB_01_hidden_existing_in_use_raises_validation_error(monkeypatch):
    room, super_clean = _make_room(monkeypatch, hidden=True, pk=1, is_in_use=True)

    with pytest.raises(ValidationError) as exc_info:
        room.clean()

    super_clean.assert_called_once_with()
    assert exc_info.value.message_dict == {"hidden": [str(ROOM_IN_USE_ERROR)]}


def test_V2_375_BB_02_not_hidden_passes(monkeypatch):
    room, super_clean = _make_room(monkeypatch, hidden=False, pk=1, is_in_use=True)

    assert room.clean() is None
    super_clean.assert_called_once_with()


def test_V2_375_BB_03_hidden_without_pk_passes(monkeypatch):
    room, super_clean = _make_room(monkeypatch, hidden=True, pk=None, is_in_use=True)

    assert room.clean() is None
    super_clean.assert_called_once_with()


def test_V2_375_BB_04_hidden_not_in_use_passes(monkeypatch):
    room, super_clean = _make_room(monkeypatch, hidden=True, pk=1, is_in_use=False)

    assert room.clean() is None
    super_clean.assert_called_once_with()
