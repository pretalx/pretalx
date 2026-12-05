# U238 (CRUDView.get_success_url) — Bộ test Hộp trắng (C2)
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


def test_crud_view_get_success_url_prefers_next_url():
    view = CRUDView()
    view.next_url = "/custom-next/"

    assert view.get_success_url() == "/custom-next/"


@pytest.mark.parametrize(
    ("action", "detail_is_update", "expected_call"),
    (
        ("delete", False, ("list", None)),
        ("update", True, ("list", None)),
        ("create", False, ("detail", "OBJ")),
    ),
)
def test_crud_view_get_success_url_routes_by_action_and_detail_flag(
    monkeypatch, action, detail_is_update, expected_call
):
    view = CRUDView()
    view.next_url = None
    view.action = action
    view.detail_is_update = detail_is_update
    view.object = "OBJ"
    monkeypatch.setattr(
        view,
        "reverse",
        lambda act, instance=None: (act, instance),
    )

    assert view.get_success_url() == expected_call
