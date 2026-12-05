# U190 (HtmlExportDownloadView.get) — Bộ test Hộp trắng (C2)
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
