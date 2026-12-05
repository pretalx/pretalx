# U162 (OrgaTableMixin.get_table_pagination) — Bộ test Hộp trắng (C2)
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


def test_orga_table_mixin_get_table_pagination_false_for_dragsort():
    view = OrgaTableMixin()
    table = SimpleNamespace(is_dragsort=True)

    assert view.get_table_pagination(table) is False


def test_orga_table_mixin_get_table_pagination_false_for_print():
    view = OrgaTableMixin()
    view.request = RequestFactory().get("/?paginate=0", HTTP_HX_PRETALX_PRINT="true")
    table = SimpleNamespace(is_dragsort=False)

    assert view.get_table_pagination(table) is False


def test_orga_table_mixin_get_table_pagination_persists_page_size_for_authenticated_user(
    monkeypatch,
):
    from django_tables2.views import SingleTableMixin

    saved_prefs = []

    class DummyPrefs:
        def set(self, key, value, commit=False):
            saved_prefs.append((key, value, commit))

    monkeypatch.setattr(
        SingleTableMixin, "get_table_pagination", lambda self, table: {"per_page": 25}
    )

    view = OrgaTableMixin()
    view.max_page_size = 100
    view.request = RequestFactory().get("/?page_size=25")
    view.request.user = SimpleNamespace(
        is_authenticated=True,
        get_event_preferences=lambda event: DummyPrefs(),
    )
    table = SimpleNamespace(name="talks", event="EVT")

    result = view.get_table_pagination(table)

    assert result == {"per_page": 25}
    assert saved_prefs == [("tables.talks.page_size", 25, True)]


def test_orga_table_mixin_get_table_pagination_skips_preference_when_unauthenticated(
    monkeypatch,
):
    from django_tables2.views import SingleTableMixin

    monkeypatch.setattr(
        SingleTableMixin, "get_table_pagination", lambda self, table: {"per_page": 25}
    )

    view = OrgaTableMixin()
    view.max_page_size = 100
    view.request = RequestFactory().get("/?page_size=25")
    view.request.user = SimpleNamespace(is_authenticated=False)
    table = SimpleNamespace(name="talks")

    assert view.get_table_pagination(table) == {"per_page": 25}
