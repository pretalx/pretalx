# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-339` (`HtmlExportTriggerView.post`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/exports.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_339_HtmlExportTriggerView_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.event.cache.get("schedule_export_cached_file") | P1: có ID file cache (truthy, vd "cached-123"); P2: không có key (None) hoặc chuỗi rỗng "" (falsy) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-339-BB-01` | Phân hoạch | cached_file_id: P1 (truthy) | cache.get("schedule_export_cached_file") trả "cached-123", stub CachedFile.objects.filter, orga_urls.html_export_download = "/orga/event/e/schedule/export/html/download/" | view.post(request, event="e") | Gọi CachedFile.objects.filter(id="cached-123").delete(), gọi cache.delete("schedule_export_cached_file"), trả về HttpResponseRedirect (302) tới "/orga/event/e/schedule/export/html/download/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-339-BB-02` | Phân hoạch | cached_file_id: P2 (None) | cache.get("schedule_export_cached_file") trả None, stub CachedFile.objects.filter | view.post(request, event="e") | Không gọi CachedFile.objects.filter và không gọi cache.delete, trả về HttpResponseRedirect (302) tới html_export_download | Đúng như kết quả mong đợi | **Pass** |
| `V2-339-BB-03` | Phân hoạch | cached_file_id: P2 ("") | cache.get("schedule_export_cached_file") trả "", stub CachedFile.objects.filter | view.post(request, event="e") | Không gọi CachedFile.objects.filter và không gọi cache.delete, trả về HttpResponseRedirect (302) tới html_export_download | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_339_HtmlExportTriggerView_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_339_HtmlExportTriggerView_post.py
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
```
