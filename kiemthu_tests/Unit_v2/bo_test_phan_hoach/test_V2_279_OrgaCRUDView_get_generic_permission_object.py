"""V2-279 (OrgaCRUDView.get_generic_permission_object) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.event`, `self.request` (thuộc tính `organiser`, khi `self.event` là `None`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-279 (OrgaCRUDView.get_generic_permission_object) — Bộ test Phân hoạch
from types import SimpleNamespace

from pretalx.common.views.generic import OrgaCRUDView


def test_V2_279_BB_01_returns_event_when_present():
    event = SimpleNamespace(slug="conf-2026")
    organiser = SimpleNamespace(slug="org-1")
    view = SimpleNamespace(event=event, request=SimpleNamespace(organiser=organiser))

    result = OrgaCRUDView.get_generic_permission_object(view)

    assert result is event


def test_V2_279_BB_02_returns_request_organiser_when_event_none():
    organiser = SimpleNamespace(slug="org-1")
    view = SimpleNamespace(event=None, request=SimpleNamespace(organiser=organiser))

    result = OrgaCRUDView.get_generic_permission_object(view)

    assert result is organiser


def test_V2_279_BB_03_returns_none_when_no_event_and_no_organiser():
    view = SimpleNamespace(event=None, request=SimpleNamespace())

    result = OrgaCRUDView.get_generic_permission_object(view)

    assert result is None
