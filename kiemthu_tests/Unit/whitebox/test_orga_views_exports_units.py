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


@pytest.mark.parametrize(
    ("export_name", "expected_slug"),
    (
        ("Talks Export", "talks-export"),
        ("!!!", "export"),
    ),
)
def test_export_download_mixin_get_async_download_filename(
    monkeypatch, export_name, expected_slug
):
    class DummyExportView(ExportDownloadMixin):
        def get_export_name(self):
            return export_name

    monkeypatch.setattr(
        export_views,
        "localtime",
        lambda timezone=None: datetime(2025, 3, 4, 15, 30, tzinfo=UTC),
    )
    view = DummyExportView()
    view.request = SimpleNamespace(event=SimpleNamespace(slug="conf25", tz="UTC"))
    view.__dict__["serializer"] = SimpleNamespace(extension="csv")

    result = view.get_async_download_filename()

    assert result == f"conf25_{expected_slug}_2025-03-04_15-30.csv"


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


@pytest.mark.parametrize("query_params", ({"async_id": "1"}, {"cached_file": "2"}))
def test_html_export_download_view_get_skips_cache_for_async_or_cached_params(
    monkeypatch, query_params
):
    view, event, cache_ops = _make_html_export_view(monkeypatch, cached_file_id="cf1")
    request = RequestFactory().get("/orga/export/html/", query_params)
    request.event = event

    result = view.get(request, event)

    assert result == "async-download"
    assert cache_ops == []


def test_html_export_download_view_get_without_cached_id_calls_async_download(
    monkeypatch,
):
    view, event, cache_ops = _make_html_export_view(monkeypatch, cached_file_id=None)
    request = RequestFactory().get("/orga/export/html/")
    request.event = event

    result = view.get(request, event)

    assert result == "async-download"
    assert cache_ops == [("get", "schedule_export_cached_file")]


def test_html_export_download_view_get_serves_existing_cached_file(monkeypatch):
    cached_file = SimpleNamespace(file="path/to/file.zip")
    view, event, cache_ops = _make_html_export_view(
        monkeypatch, cached_file_id="cf1", cached_file=cached_file
    )
    request = RequestFactory().get("/orga/export/html/")
    request.event = event

    result = view.get(request, event)

    assert result == ("served", cached_file)
    assert cache_ops == [("get", "schedule_export_cached_file")]


@pytest.mark.parametrize(
    "cached_file",
    (None, SimpleNamespace(file=None)),
)
def test_html_export_download_view_get_deletes_stale_cache_and_falls_back(
    monkeypatch, cached_file
):
    view, event, cache_ops = _make_html_export_view(
        monkeypatch, cached_file_id="cf1", cached_file=cached_file
    )
    request = RequestFactory().get("/orga/export/html/")
    request.event = event

    result = view.get(request, event)

    assert result == "async-download"
    assert cache_ops == [
        ("get", "schedule_export_cached_file"),
        ("delete", "schedule_export_cached_file"),
    ]
