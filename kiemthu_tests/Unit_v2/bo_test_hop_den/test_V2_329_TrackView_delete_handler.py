"""V2-329 (TrackView.delete_handler) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.object (trạng thái can_delete_track(self.object)), Trạng thái thực thi super().delete_handler (khi P1)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.db.models.deletion import ProtectedError

from django.utils.translation import override

from pretalx.orga.views import cfp as cfp_views

from pretalx.orga.views.cfp import TrackView

pytestmark = pytest.mark.unit

def _make_view():
    view = TrackView()
    view.object = SimpleNamespace(pk=1, name="Track A")
    view.delete_view = MagicMock(return_value="DELETE_VIEW_RESPONSE")
    return view

def test_v2_329_bb_01_cannot_delete_track(monkeypatch):
    """V2-329-BB-01: can_delete_track trả False -> báo lỗi và gọi delete_view."""
    view = _make_view()
    request = SimpleNamespace()
    err_mock = MagicMock()
    super_mock = MagicMock(return_value="SUPER_RESPONSE")

    monkeypatch.setattr(cfp_views, "can_delete_track", lambda obj: False)
    monkeypatch.setattr(cfp_views.messages, "error", err_mock)
    monkeypatch.setattr(TrackView.__mro__[1], "delete_handler", super_mock, raising=False)

    with override("en"):
        res = view.delete_handler(request, pk=1)

    assert res == "DELETE_VIEW_RESPONSE"
    err_mock.assert_called_once()
    assert str(err_mock.call_args[0][1]) == (
        "This track is in use in a proposal and cannot be deleted."
    )
    view.delete_view.assert_called_once_with(request, pk=1)
    super_mock.assert_not_called()

def test_v2_329_bb_02_can_delete_track_success(monkeypatch):
    """V2-329-BB-02: can_delete_track trả True và super().delete_handler thành công."""
    view = _make_view()
    request = SimpleNamespace()
    err_mock = MagicMock()
    super_mock = MagicMock(return_value="SUPER_RESPONSE")

    monkeypatch.setattr(cfp_views, "can_delete_track", lambda obj: True)
    monkeypatch.setattr(cfp_views.messages, "error", err_mock)
    monkeypatch.setattr(TrackView.__mro__[1], "delete_handler", super_mock, raising=False)

    res = view.delete_handler(request, pk=1)

    assert res == "SUPER_RESPONSE"
    super_mock.assert_called_once_with(request, pk=1)
    err_mock.assert_not_called()
    view.delete_view.assert_not_called()

def test_v2_329_bb_03_can_delete_track_race_protected_error(monkeypatch):
    """V2-329-BB-03: can_delete_track trả True nhưng super().delete_handler ném ProtectedError."""
    view = _make_view()
    request = SimpleNamespace()
    err_mock = MagicMock()
    super_mock = MagicMock(side_effect=ProtectedError("in use", set()))

    monkeypatch.setattr(cfp_views, "can_delete_track", lambda obj: True)
    monkeypatch.setattr(cfp_views.messages, "error", err_mock)
    monkeypatch.setattr(TrackView.__mro__[1], "delete_handler", super_mock, raising=False)

    with override("en"):
        res = view.delete_handler(request, pk=1)

    assert res == "DELETE_VIEW_RESPONSE"
    err_mock.assert_called_once()
    assert str(err_mock.call_args[0][1]) == (
        "This track is in use in a proposal and cannot be deleted."
    )
    view.delete_view.assert_called_once_with(request, pk=1)
