"""V2-228 (EventStartpage.can_submit) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.request.event.cfp.is_open_without_access_code`, `self.access_code` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-228 (EventStartpage.can_submit) — Bộ test Hộp đen (Phân hoạch)
from types import SimpleNamespace

import pytest

from pretalx.cfp.views.event import EventStartpage

pytestmark = pytest.mark.unit


def _make_view(is_open, access_code):
    view = object.__new__(EventStartpage)
    view.request = SimpleNamespace(
        event=SimpleNamespace(
            cfp=SimpleNamespace(is_open_without_access_code=is_open)
        )
    )
    view.access_code = access_code
    return view


def test_v2_228_bb_01_open_without_access_code_returns_true():
    view = _make_view(is_open=True, access_code=None)
    assert view.can_submit() is True


def test_v2_228_bb_02_closed_with_valid_access_code_returns_true():
    view = _make_view(is_open=False, access_code=SimpleNamespace(is_valid=True))
    assert view.can_submit() is True


def test_v2_228_bb_03_closed_with_invalid_access_code_returns_false():
    view = _make_view(is_open=False, access_code=SimpleNamespace(is_valid=False))
    assert view.can_submit() is False


def test_v2_228_bb_04_closed_without_access_code_returns_false():
    view = _make_view(is_open=False, access_code=None)
    assert view.can_submit() is False
