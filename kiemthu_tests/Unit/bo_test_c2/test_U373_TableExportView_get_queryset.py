# U373 (TableExportView.get_queryset) — Bộ test Hộp trắng (C2)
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


def test_table_export_view_get_queryset_filters_by_usable_table_names(monkeypatch):
    class TableA:
        pass

    class TableB:
        pass

    filter_calls = []
    event = SimpleNamespace(
        table_exports=SimpleNamespace(
            filter=lambda **kwargs: filter_calls.append(kwargs) or "filtered-qs"
        )
    )
    monkeypatch.setattr(
        export_views,
        "usable_export_tables",
        lambda ev, user: [TableA, TableB],
    )
    view = TableExportView()
    view.request = SimpleNamespace(event=event, user=SimpleNamespace(pk=1))

    result = view.get_queryset()

    assert result == "filtered-qs"
    assert filter_calls == [{"table__in": {"TableA", "TableB"}}]
