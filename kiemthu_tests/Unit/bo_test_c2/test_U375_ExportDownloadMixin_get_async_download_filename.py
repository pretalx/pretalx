# U375 (ExportDownloadMixin.get_async_download_filename) — Bộ test Hộp trắng (C2)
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
