"""V2-331 (AccessCodeView.get_form_kwargs) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.GET.get("track"), kwargs từ super().get_form_kwargs()
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
