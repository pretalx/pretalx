"""V2-335 (EventWizard.dispatch) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.has_permission(), self.organisers.exists()
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.core.exceptions import PermissionDenied

from pretalx.orga.views.event import EventWizard

pytestmark = pytest.mark.unit

def _make_view(has_perm, has_organisers):
    view = EventWizard()
    view.has_permission = lambda: has_perm
    view.organisers = SimpleNamespace(exists=lambda: has_organisers)
    return view

def test_v2_335_bb_01_has_permission_and_no_organisers(monkeypatch):
    """V2-335-BB-01: has_permission()=True và organisers.exists()=False -> PermissionDenied."""
    view = _make_view(has_perm=True, has_organisers=False)
    super_mock = MagicMock()
    monkeypatch.setattr(EventWizard.__mro__[1], "dispatch", super_mock, raising=False)

    with pytest.raises(PermissionDenied):
        view.dispatch(SimpleNamespace())
    super_mock.assert_not_called()

def test_v2_335_bb_02_has_permission_and_has_organisers(monkeypatch):
    """V2-335-BB-02: has_permission()=True và organisers.exists()=True -> gọi super().dispatch."""
    view = _make_view(has_perm=True, has_organisers=True)
    req = SimpleNamespace()
    super_mock = MagicMock(return_value="SUPER_DISPATCH")
    monkeypatch.setattr(EventWizard.__mro__[1], "dispatch", super_mock, raising=False)

    assert view.dispatch(req) == "SUPER_DISPATCH"
    super_mock.assert_called_once_with(req)

def test_v2_335_bb_03_no_permission_short_circuits(monkeypatch):
    """V2-335-BB-03: has_permission()=False -> ngắn mạch and, gọi super().dispatch."""
    view = _make_view(has_perm=False, has_organisers=False)
    req = SimpleNamespace()
    super_mock = MagicMock(return_value="SUPER_DISPATCH")
    monkeypatch.setattr(EventWizard.__mro__[1], "dispatch", super_mock, raising=False)

    assert view.dispatch(req) == "SUPER_DISPATCH"
    super_mock.assert_called_once_with(req)
