# U343 (CreateOrUpdateView.get_log_action) — Bộ test Hộp trắng (C2)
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
    ("permission_action", "expected"),
    (
        ("create", ".create"),
        ("update", ".update"),
    ),
)
def test_create_or_update_view_get_log_action(permission_action, expected):
    view = CreateOrUpdateView()
    view.permission_action = permission_action

    assert view.get_log_action() == expected
