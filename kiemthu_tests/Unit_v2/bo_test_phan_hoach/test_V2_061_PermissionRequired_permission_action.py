"""V2-061 (PermissionRequired.permission_action) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: self.kwargs, self.create_permission_required, self._check_permission(create_perm), self._check_permission(write_perm) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-061 (PermissionRequired.permission_action) — Bộ test Phân hoạch (Equivalence Partitioning)
import pytest
from django.http import Http404

from pretalx.common.views.mixins import PermissionRequired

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
