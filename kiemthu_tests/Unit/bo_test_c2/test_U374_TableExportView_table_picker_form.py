# U374 (TableExportView.table_picker_form) — Bộ test Hộp trắng (C2)
from datetime import UTC, datetime
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.orga.views import exports as export_views
from pretalx.orga.views.exports import (
    ExportDownloadMixin,
    HtmlExportDownloadView,
    TableExportView,
)


pytestmark = pytest.mark.unit

def _make_html_export_view(monkeypatch, cached_file_id=None, cached_file=None):
    cache_ops = []

    class DummyCache:
        def get(self, key):
            cache_ops.append(("get", key))
            return cached_file_id

        def delete(self, key):
            cache_ops.append(("delete", key))

    monkeypatch.setattr(
        export_views.CachedFile.objects,
        "filter",
        lambda **kwargs: SimpleNamespace(first=lambda: cached_file),
    )
    view = HtmlExportDownloadView()
    monkeypatch.setattr(
        view, "_serve_cached_file", lambda req, cf: ("served", cf)
    )
    monkeypatch.setattr(
        view, "handle_async_download", lambda req: "async-download"
    )
    event = SimpleNamespace(cache=DummyCache())
    return view, event, cache_ops


def test_table_export_view_table_picker_form_returns_none_when_table_selected():
    view = TableExportView()
    view.__dict__["export_table_class"] = object()

    assert view.table_picker_form is None


def test_table_export_view_table_picker_form_returns_form_when_no_table(monkeypatch):
    captured = {}

    def fake_form(*, choices):
        captured["choices"] = choices
        return "picker-form"

    monkeypatch.setattr(export_views, "TablePickerForm", fake_form)
    view = TableExportView()
    view.__dict__["export_table_class"] = None
    view.__dict__["export_table_choices"] = [("TableA", "Table A")]

    assert view.table_picker_form == "picker-form"
    assert captured["choices"] == [("TableA", "Table A")]
