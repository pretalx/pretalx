# V2-061 (PermissionRequired.permission_action) — Bộ test Hộp trắng (C2)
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


def test_c2_kwargs_no_id_create_perm_denied_raises_404():
    # L177->L178 (T), L178->L180 (T), L180->L181 (T)
    view = _make_view(kwargs={"event": "demo"}, create_perm="perm.create", allowed=())
    with pytest.raises(Http404):
        _ = view.permission_action


def test_c2_kwargs_no_id_create_perm_allowed_returns_create():
    # L177->L178 (T), L178->L180 (T), L180->L182 (F)
    view = _make_view(
        kwargs={"event": "demo"}, create_perm="perm.create", allowed=("perm.create",)
    )
    assert view.permission_action == "create"


def test_c2_kwargs_no_id_no_create_perm_write_allowed():
    # L177->L178 (T), L178->L183 (F), L183->L185 (T)
    view = _make_view(
        kwargs={"event": "demo"}, create_perm=None, allowed=("event.update",)
    )
    assert view.permission_action == "create"


def test_c2_kwargs_no_id_no_create_perm_write_denied():
    # L177->L178 (T), L178->L183 (F), L183->L186 (F)
    view = _make_view(kwargs={"event": "demo"}, create_perm=None, allowed=())
    assert view.permission_action == "view"


def test_c2_kwargs_with_pk_write_allowed():
    # L177->L187 (F), L187->L188 (T)
    view = _make_view(kwargs={"pk": 10}, allowed=("event.update",))
    assert view.permission_action == "edit"


def test_c2_kwargs_empty_write_denied():
    # L177->L187 (F), L187->L189 (F)
    view = _make_view(kwargs={}, allowed=())
    assert view.permission_action == "view"
