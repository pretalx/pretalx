# U344 (CRUDView.permission_object) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.common.views import generic
from pretalx.common.views.generic import (
    CRUDView,
    CreateOrUpdateView,
    FormLoggingMixin,
    OrgaTableMixin,
)
from pretalx.common.tables.table import PretalxTable


pytestmark = pytest.mark.unit

def _make_form(*, instance=None, changed=True):
    saved = []

    def save():
        saved.append(instance)

    return SimpleNamespace(
        instance=instance,
        save=save,
        has_changed=lambda: changed,
        saved=saved,
    )


@pytest.mark.parametrize(
    ("is_generic", "expected"),
    (
        (True, "generic-perm-obj"),
        (False, "instance-perm-obj"),
    ),
)
def test_crud_view_permission_object(monkeypatch, is_generic, expected):
    view = CRUDView()
    view.is_generic = is_generic
    monkeypatch.setattr(view, "get_generic_permission_object", lambda: "generic-perm-obj")
    monkeypatch.setattr(view, "get_permission_object", lambda: "instance-perm-obj")

    assert view.permission_object == expected
