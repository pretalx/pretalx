# V2-339 (HtmlExportTriggerView.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import exports as exports_views
from pretalx.orga.views.exports import HtmlExportTriggerView

pytestmark = pytest.mark.unit


def test_v2_339_c2_branch_true_cached_file_exists(monkeypatch):
    """Nhánh C2: L341→L342 (Đúng) - cached_file_id truthy."""
    view = HtmlExportTriggerView()
    cache_delete = MagicMock()
    request = SimpleNamespace(
        event=SimpleNamespace(
            cache=SimpleNamespace(get=lambda k: "abc", delete=cache_delete),
            orga_urls=SimpleNamespace(html_export_download="/download/"),
        )
    )
    qs_delete = MagicMock()
    filter_mock = MagicMock(return_value=SimpleNamespace(delete=qs_delete))
    monkeypatch.setattr(
        exports_views,
        "CachedFile",
        SimpleNamespace(objects=SimpleNamespace(filter=filter_mock)),
    )

    res = view.post(request, event="e")

    assert res.status_code == 302
    assert res["Location"] == "/download/"
    filter_mock.assert_called_once_with(id="abc")
    qs_delete.assert_called_once_with()
    cache_delete.assert_called_once_with("schedule_export_cached_file")


def test_v2_339_c2_branch_false_no_cached_file(monkeypatch):
    """Nhánh C2: L341→L344 (Sai) - cached_file_id falsy."""
    view = HtmlExportTriggerView()
    cache_delete = MagicMock()
    request = SimpleNamespace(
        event=SimpleNamespace(
            cache=SimpleNamespace(get=lambda k: None, delete=cache_delete),
            orga_urls=SimpleNamespace(html_export_download="/download/"),
        )
    )
    filter_mock = MagicMock()
    monkeypatch.setattr(
        exports_views,
        "CachedFile",
        SimpleNamespace(objects=SimpleNamespace(filter=filter_mock)),
    )

    res = view.post(request, event="e")

    assert res.status_code == 302
    assert res["Location"] == "/download/"
    filter_mock.assert_not_called()
    cache_delete.assert_not_called()
