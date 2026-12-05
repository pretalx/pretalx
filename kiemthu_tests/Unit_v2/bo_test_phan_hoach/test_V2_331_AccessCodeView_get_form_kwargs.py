"""V2-331 (AccessCodeView.get_form_kwargs) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.request.GET.get("track")`, `kwargs` từ `super().get_form_kwargs()` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-331 (AccessCodeView.get_form_kwargs) — Bộ test Phân hoạch (Equivalence Partitioning)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views.cfp import AccessCodeView

pytestmark = pytest.mark.unit


def _make_view(get_params, track_result=None):
    view = AccessCodeView()
    filter_mock = MagicMock(return_value=SimpleNamespace(first=lambda: track_result))
    view.request = SimpleNamespace(
        GET=get_params,
        event=SimpleNamespace(tracks=SimpleNamespace(filter=filter_mock)),
    )
    return view, filter_mock


def test_v2_331_bb_01_valid_track_without_initial(monkeypatch):
    """V2-331-BB-01: GET['track'] khớp track hợp lệ, kwargs chưa có 'initial'."""
    track_obj = SimpleNamespace(pk=5, name="Main")
    view, filter_mock = _make_view({"track": "5"}, track_result=track_obj)
    monkeypatch.setattr(
        AccessCodeView.__mro__[1], "get_form_kwargs", lambda self: {}, raising=False
    )

    result = view.get_form_kwargs()

    assert result == {"initial": {"tracks": [track_obj]}}
    filter_mock.assert_called_once_with(pk="5")


def test_v2_331_bb_02_valid_track_preserves_existing_initial(monkeypatch):
    """V2-331-BB-02: GET['track'] khớp track hợp lệ, kwargs đã có 'initial'."""
    track_obj = SimpleNamespace(pk=5, name="Main")
    view, _ = _make_view({"track": "5"}, track_result=track_obj)
    monkeypatch.setattr(
        AccessCodeView.__mro__[1],
        "get_form_kwargs",
        lambda self: {"initial": {"code": "VIP"}},
        raising=False,
    )

    result = view.get_form_kwargs()

    assert result == {"initial": {"code": "VIP", "tracks": [track_obj]}}


def test_v2_331_bb_03_missing_track_param(monkeypatch):
    """V2-331-BB-03: GET không có tham số 'track'."""
    view, filter_mock = _make_view({})
    monkeypatch.setattr(
        AccessCodeView.__mro__[1],
        "get_form_kwargs",
        lambda self: {"foo": "bar"},
        raising=False,
    )

    result = view.get_form_kwargs()

    assert result == {"foo": "bar"}
    filter_mock.assert_not_called()


def test_v2_331_bb_04_empty_track_param(monkeypatch):
    """V2-331-BB-04: GET['track'] là chuỗi rỗng ''."""
    view, filter_mock = _make_view({"track": ""})
    monkeypatch.setattr(
        AccessCodeView.__mro__[1],
        "get_form_kwargs",
        lambda self: {"foo": "bar"},
        raising=False,
    )

    result = view.get_form_kwargs()

    assert result == {"foo": "bar"}
    filter_mock.assert_not_called()


def test_v2_331_bb_05_nonexistent_track_param(monkeypatch):
    """V2-331-BB-05: GET['track'] không khớp track nào trong event."""
    view, filter_mock = _make_view({"track": "999"}, track_result=None)
    monkeypatch.setattr(
        AccessCodeView.__mro__[1], "get_form_kwargs", lambda self: {}, raising=False
    )

    result = view.get_form_kwargs()

    assert result == {}
    filter_mock.assert_called_once_with(pk="999")
