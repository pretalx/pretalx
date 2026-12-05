"""V2-061 (PermissionRequired.permission_action) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: self.kwargs (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-061 (PermissionRequired.permission_action) — Bộ test Giá trị biên & Cận biên (BVA)
import pytest

from pretalx.common.views.mixins import PermissionRequired

pytestmark = pytest.mark.unit


def _make_view(*, kwargs, allowed=("event.update",)):
    view = object.__new__(PermissionRequired)
    view.kwargs = kwargs
    view.create_permission_required = None
    view.write_permission_required = "event.update"
    view._check_permission = lambda perm: perm in allowed
    return view


def test_v2_061_bb_08_empty_kwargs_boundary():
    view = _make_view(kwargs={})
    assert view.permission_action == "edit"


def test_v2_061_bb_09_single_non_id_kwarg_near_boundary():
    view = _make_view(kwargs={"event": "demo"})
    assert view.permission_action == "create"
