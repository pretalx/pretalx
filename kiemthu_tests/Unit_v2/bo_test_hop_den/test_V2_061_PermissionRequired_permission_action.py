"""V2-061 (PermissionRequired.permission_action) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.kwargs
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.create_permission_required, self._check_permission(create_perm), self._check_permission(write_perm)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from django.http import Http404
from pretalx.common.views.mixins import PermissionRequired

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_view(*, kwargs, create_perm=None, write_perm="event.update", allowed=()):
    view = object.__new__(PermissionRequired)
    if kwargs is not None:
        view.kwargs = kwargs
    view.create_permission_required = create_perm
    view.write_permission_required = write_perm
    view._check_permission = lambda perm: perm in allowed
    return view

def test_v2_061_bb_01_create_perm_allowed():
    view = _make_view(
        kwargs={"event": "demo"},
        create_perm="event.create",
        allowed=("event.create",),
    )
    assert view.permission_action == "create"

def test_v2_061_bb_02_create_perm_denied_raises_404():
    view = _make_view(
        kwargs={"event": "demo"},
        create_perm="event.create",
        allowed=(),
    )
    with pytest.raises(Http404):
        _ = view.permission_action

def test_v2_061_bb_03_no_create_perm_write_allowed():
    view = _make_view(
        kwargs={"event": "demo"},
        create_perm=None,
        write_perm="event.update",
        allowed=("event.update",),
    )
    assert view.permission_action == "create"

def test_v2_061_bb_04_no_create_perm_write_denied():
    view = _make_view(
        kwargs={"event": "demo"},
        create_perm=None,
        write_perm="event.update",
        allowed=(),
    )
    assert view.permission_action == "view"

def test_v2_061_bb_05_kwargs_with_pk_write_allowed():
    view = _make_view(
        kwargs={"event": "demo", "pk": 1},
        write_perm="event.update",
        allowed=("event.update",),
    )
    assert view.permission_action == "edit"

def test_v2_061_bb_06_kwargs_with_code_write_denied():
    view = _make_view(
        kwargs={"event": "demo", "code": "ABC123"},
        write_perm="event.update",
        allowed=(),
    )
    assert view.permission_action == "view"

def test_v2_061_bb_07_kwargs_missing_write_allowed():
    view = _make_view(
        kwargs=None,
        write_perm="event.update",
        allowed=("event.update",),
    )
    assert view.permission_action == "edit"

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_view_bva(*, kwargs, allowed=("event.update",)):
    view = object.__new__(PermissionRequired)
    view.kwargs = kwargs
    view.create_permission_required = None
    view.write_permission_required = "event.update"
    view._check_permission = lambda perm: perm in allowed
    return view

def test_v2_061_bb_08_empty_kwargs_boundary():
    view = _make_view_bva(kwargs={})
    assert view.permission_action == "edit"

def test_v2_061_bb_09_single_non_id_kwarg_near_boundary():
    view = _make_view_bva(kwargs={"event": "demo"})
    assert view.permission_action == "create"
