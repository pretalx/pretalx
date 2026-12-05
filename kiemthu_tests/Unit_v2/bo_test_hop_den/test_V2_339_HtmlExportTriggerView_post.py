"""V2-339 (HtmlExportTriggerView.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.event.cache.get("schedule_export_cached_file")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import exports as exports_views

from pretalx.orga.views.exports import HtmlExportTriggerView

pytestmark = pytest.mark.unit

def _make_request(cached_file_id, download_url="/orga/event/e/schedule/export/html/download/"):
    cache_delete = MagicMock()
    cache = SimpleNamespace(
        get=MagicMock(return_value=cached_file_id),
        delete=cache_delete,
    )
    event_obj = SimpleNamespace(
        cache=cache,
        orga_urls=SimpleNamespace(html_export_download=download_url),
    )
    return SimpleNamespace(event=event_obj), cache_delete

def test_v2_339_bb_01_cached_file_present(monkeypatch):
    """V2-339-BB-01: cache có cached_file_id -> xóa CachedFile, xóa cache và redirect."""
    view = HtmlExportTriggerView()
    request, cache_delete = _make_request("cached-123")
    qs_delete = MagicMock()
    filter_mock = MagicMock(return_value=SimpleNamespace(delete=qs_delete))
    monkeypatch.setattr(
        exports_views,
        "CachedFile",
        SimpleNamespace(objects=SimpleNamespace(filter=filter_mock)),
    )

    res = view.post(request, event="e")

    assert res.status_code == 302
    assert res["Location"] == "/orga/event/e/schedule/export/html/download/"
    filter_mock.assert_called_once_with(id="cached-123")
    qs_delete.assert_called_once_with()
    cache_delete.assert_called_once_with("schedule_export_cached_file")

def test_v2_339_bb_02_cached_file_none(monkeypatch):
    """V2-339-BB-02: cache trả None -> không xóa CachedFile/cache, vẫn redirect."""
    view = HtmlExportTriggerView()
    request, cache_delete = _make_request(None)
    filter_mock = MagicMock()
    monkeypatch.setattr(
        exports_views,
        "CachedFile",
        SimpleNamespace(objects=SimpleNamespace(filter=filter_mock)),
    )

    res = view.post(request, event="e")

    assert res.status_code == 302
    assert res["Location"] == "/orga/event/e/schedule/export/html/download/"
    filter_mock.assert_not_called()
    cache_delete.assert_not_called()

def test_v2_339_bb_03_cached_file_empty_string(monkeypatch):
    """V2-339-BB-03: cache trả '' (falsy) -> không xóa CachedFile/cache, vẫn redirect."""
    view = HtmlExportTriggerView()
    request, cache_delete = _make_request("")
    filter_mock = MagicMock()
    monkeypatch.setattr(
        exports_views,
        "CachedFile",
        SimpleNamespace(objects=SimpleNamespace(filter=filter_mock)),
    )

    res = view.post(request, event="e")

    assert res.status_code == 302
    assert res["Location"] == "/orga/event/e/schedule/export/html/download/"
    filter_mock.assert_not_called()
    cache_delete.assert_not_called()
