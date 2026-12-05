"""V2-183 (RoomView.get_generic_title) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `instance`, `self.action` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace

from pretalx.common.text.phrases import phrases
from pretalx.orga.views.schedule import RoomView


def test_V2_183_BB_01_with_instance_returns_quoted_room_name():
    view = SimpleNamespace(action="update")
    instance = SimpleNamespace(name="Main Hall")

    result = RoomView.get_generic_title(view, instance=instance)

    expected = f"Room {phrases.base.quotation_open}Main Hall{phrases.base.quotation_close}"
    assert str(result) == expected


def test_V2_183_BB_02_no_instance_create_action_returns_new_room():
    view = SimpleNamespace(action="create")

    result = RoomView.get_generic_title(view, instance=None)

    assert str(result) == "New room"


def test_V2_183_BB_03_no_instance_other_action_returns_rooms():
    view = SimpleNamespace(action="list")

    result = RoomView.get_generic_title(view, instance=None)

    assert str(result) == "Rooms"
