# U345 (CRUDView.get_back_button) — Bộ test Hộp trắng (C2)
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
    ("next_url", "expected_url"),
    (
        ("/back-here/", "/back-here/"),
        (None, "/list-url/"),
    ),
)
def test_crud_view_get_back_button(monkeypatch, next_url, expected_url):
    view = CRUDView()
    view.next_url = next_url
    monkeypatch.setattr(view, "reverse", lambda action: "/list-url/")
    monkeypatch.setattr(generic, "back_button", lambda url: f"btn:{url}")

    assert view.get_back_button() == f"btn:{expected_url}"
