# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-333` (`EventReviewSettings.get`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_333_EventReviewSettings_get.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request (trạng thái is_htmx(request)) | P1: True (HTMX request); P2: False (request thường) | không có |
| Request (giá trị get_htmx_target(request)) | P1: bắt đầu bằng "table-content" (vd "table-content", "table-content-main"); P2: không bắt đầu bằng "table-content" (vd "sidebar", "") | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-333-BB-01` | Phân hoạch | is_htmx: P1; target: P1 (khớp chính xác) | is_htmx trả True, get_htmx_target trả "table-content", request.get_full_path() trả "/orga/event/e/settings/review/?page=2" | view.get(request) | Gọi render(request, "common/includes/table.html#table-content", {"table": view.table}), gắn response["HX-Push-Url"] = "/orga/event/e/settings/review/?page=2", trả về response | Đúng như kết quả mong đợi | **Pass** |
| `V2-333-BB-02` | Phân hoạch | is_htmx: P1; target: P1 (tiền tố "table-content-") | is_htmx trả True, get_htmx_target trả "table-content-scores", request.get_full_path() trả "/orga/event/e/settings/review/" | view.get(request) | Render partial bảng và gắn response["HX-Push-Url"] = "/orga/event/e/settings/review/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-333-BB-03` | Phân hoạch | is_htmx: P1; target: P2 | is_htmx trả True, get_htmx_target trả "sidebar" | view.get(request) | Không gọi render, gọi và trả về super().get(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-333-BB-04` | Phân hoạch | is_htmx: P2 | is_htmx trả False | view.get(request) | Không gọi get_htmx_target và render, gọi và trả về super().get(request) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_333_EventReviewSettings_get.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_333_EventReviewSettings_get.py
"""V2-333 (EventReviewSettings.get) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request (trạng thái is_htmx(request)), request (giá trị get_htmx_target(request))
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.http import HttpResponse

from pretalx.orga.views import event as event_views

from pretalx.orga.views.event import EventReviewSettings

pytestmark = pytest.mark.unit

def _make_view():
    view = EventReviewSettings()
    view.table = SimpleNamespace(name="review-table")
    return view

def test_v2_333_bb_01_htmx_exact_table_content_target(monkeypatch):
    """V2-333-BB-01: is_htmx=True và target='table-content' -> render partial + HX-Push-Url."""
    view = _make_view()
    request = SimpleNamespace(get_full_path=lambda: "/orga/event/e/settings/review/?page=2")
    rendered = HttpResponse("partial")
    render_mock = MagicMock(return_value=rendered)
    super_mock = MagicMock()

    monkeypatch.setattr(event_views, "is_htmx", lambda req: True)
    monkeypatch.setattr(event_views, "get_htmx_target", lambda req: "table-content")
    monkeypatch.setattr(event_views, "render", render_mock)
    monkeypatch.setattr(EventReviewSettings.__mro__[1], "get", super_mock, raising=False)

    res = view.get(request)

    assert res is rendered
    assert res["HX-Push-Url"] == "/orga/event/e/settings/review/?page=2"
    render_mock.assert_called_once_with(
        request, "common/includes/table.html#table-content", {"table": view.table}
    )
    super_mock.assert_not_called()

def test_v2_333_bb_02_htmx_prefix_table_content_target(monkeypatch):
    """V2-333-BB-02: is_htmx=True và target='table-content-scores' -> render partial + HX-Push-Url."""
    view = _make_view()
    request = SimpleNamespace(get_full_path=lambda: "/orga/event/e/settings/review/")
    rendered = HttpResponse("partial")

    monkeypatch.setattr(event_views, "is_htmx", lambda req: True)
    monkeypatch.setattr(event_views, "get_htmx_target", lambda req: "table-content-scores")
    monkeypatch.setattr(event_views, "render", MagicMock(return_value=rendered))

    res = view.get(request)

    assert res is rendered
    assert res["HX-Push-Url"] == "/orga/event/e/settings/review/"

def test_v2_333_bb_03_htmx_other_target(monkeypatch):
    """V2-333-BB-03: is_htmx=True nhưng target='sidebar' -> gọi super().get."""
    view = _make_view()
    request = SimpleNamespace(get_full_path=lambda: "/orga/event/e/settings/review/")
    render_mock = MagicMock()
    super_mock = MagicMock(return_value="SUPER_GET")

    monkeypatch.setattr(event_views, "is_htmx", lambda req: True)
    monkeypatch.setattr(event_views, "get_htmx_target", lambda req: "sidebar")
    monkeypatch.setattr(event_views, "render", render_mock)
    monkeypatch.setattr(EventReviewSettings.__mro__[1], "get", super_mock, raising=False)

    res = view.get(request)

    assert res == "SUPER_GET"
    render_mock.assert_not_called()
    super_mock.assert_called_once_with(request)

def test_v2_333_bb_04_non_htmx_request(monkeypatch):
    """V2-333-BB-04: is_htmx=False -> không gọi get_htmx_target/render, gọi super().get."""
    view = _make_view()
    request = SimpleNamespace(get_full_path=lambda: "/orga/event/e/settings/review/")
    target_mock = MagicMock()
    render_mock = MagicMock()
    super_mock = MagicMock(return_value="SUPER_GET")

    monkeypatch.setattr(event_views, "is_htmx", lambda req: False)
    monkeypatch.setattr(event_views, "get_htmx_target", target_mock)
    monkeypatch.setattr(event_views, "render", render_mock)
    monkeypatch.setattr(EventReviewSettings.__mro__[1], "get", super_mock, raising=False)

    res = view.get(request)

    assert res == "SUPER_GET"
    target_mock.assert_not_called()
    render_mock.assert_not_called()
    super_mock.assert_called_once_with(request)
```
