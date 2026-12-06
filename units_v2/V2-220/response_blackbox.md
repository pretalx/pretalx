# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-220` (`ScheduleViewSet.redirect_version`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/views/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_220_ScheduleViewSet_redirect_version.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tham số latest (request.query_params.get('latest')) | P1: được bật (truthy, vd '1') → ưu tiên tìm lịch 'latest'; P2: vắng mặt hoặc falsy → dùng tham số version | không có |
| Tham số version (request.query_params.get('version')) | P1: chuỗi tên phiên bản (vd '1.0') → tìm lịch theo phiên bản; P2: vắng mặt (None) | không có |
| Slug sự kiện (event) | P1: slug sự kiện hợp lệ ('demo') → tạo URL đích api:schedule-detail | không có |
| Kết quả tìm lịch (get_schedule) | P1: tìm thấy đối tượng lịch có pk → tiếp tục kiểm tra quyền | P2: không tìm thấy lịch (None) → ném Http404 |
| Quyền xem lịch (self.has_perm('view')) | P1: có quyền xem (True) → trả về HttpResponse 200 text/plain | P2: không có quyền xem (False) → ném Http404 |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-220-BB-01` | Phân hoạch | latest: P1; version: P1; event: P1; tìm lịch: P1; quyền xem: P1 | get_schedule(event, "latest") trả về schedule(pk=42); has_perm("view", schedule) == True | redirect_version(request(query_params={"latest": "1", "version": "1.0"}), event="demo") | HttpResponse status 200, content_type="text/plain", body là URL tuyệt đối tới api:schedule-detail (pk=42) | Đúng như kết quả mong đợi | **Pass** |
| `V2-220-BB-02` | Phân hoạch | latest: P2; version: P1; event: P1; tìm lịch: P1; quyền xem: P1 | get_schedule(event, "1.0") trả về schedule(pk=7); has_perm("view", schedule) == True | redirect_version(request(query_params={"version": "1.0"}), event="demo") | HttpResponse status 200, content_type="text/plain", body là URL tuyệt đối tới api:schedule-detail (pk=7) | Đúng như kết quả mong đợi | **Pass** |
| `V2-220-BB-03` | Phân hoạch | latest: P2; version: P2; event: P1; tìm lịch: P2 (None) | get_schedule(event, None) trả về None | redirect_version(request(query_params={}), event="demo") | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-220-BB-04` | Phân hoạch | latest: P2; version: P1; event: P1; tìm lịch: P1; quyền xem: P2 (False) | get_schedule(event, "1.0") trả về schedule(pk=7); has_perm("view", schedule) == False | redirect_version(request(query_params={"version": "1.0"}), event="demo") | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_220_ScheduleViewSet_redirect_version.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_220_ScheduleViewSet_redirect_version.py
"""V2-220 (ScheduleViewSet.redirect_version) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.query_params (latest, version), Trạng thái lịch & quyền xem (schedule, self.has_perm("view", schedule))
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.http import Http404, HttpResponse

from pretalx.api.views import schedule as schedule_views

from pretalx.api.views.schedule import ScheduleViewSet

pytestmark = pytest.mark.unit

def _make_request(query_params):
    return SimpleNamespace(
        query_params=query_params,
        build_absolute_uri=lambda path: f"https://example.org{path}",
    )

def test_v2_220_bb_01_latest_param_redirects_with_text_plain(monkeypatch):
    seen = {}

    def fake_get_schedule(event, version):
        seen["version"] = version
        return SimpleNamespace(pk=42)

    monkeypatch.setattr(schedule_views, "get_schedule", fake_get_schedule)
    monkeypatch.setattr(
        schedule_views,
        "reverse",
        lambda name, kwargs: f"/api/events/{kwargs['event']}/schedules/{kwargs['pk']}/",
    )
    view = SimpleNamespace(
        event=SimpleNamespace(slug="demo"),
        has_perm=lambda perm, obj: perm == "view" and obj.pk == 42,
    )
    request = _make_request({"latest": "1", "version": "1.0"})

    response = ScheduleViewSet.redirect_version(view, request, event="demo")

    assert seen["version"] == "latest"
    assert isinstance(response, HttpResponse)
    assert response.status_code == 200
    assert response["Content-Type"].startswith("text/plain")
    assert response.content == b"https://example.org/api/events/demo/schedules/42/"

def test_v2_220_bb_02_version_param_redirects_with_text_plain(monkeypatch):
    seen = {}

    def fake_get_schedule(event, version):
        seen["version"] = version
        return SimpleNamespace(pk=7)

    monkeypatch.setattr(schedule_views, "get_schedule", fake_get_schedule)
    monkeypatch.setattr(
        schedule_views,
        "reverse",
        lambda name, kwargs: f"/api/events/{kwargs['event']}/schedules/{kwargs['pk']}/",
    )
    view = SimpleNamespace(
        event=SimpleNamespace(slug="demo"),
        has_perm=lambda perm, obj: True,
    )
    request = _make_request({"version": "1.0"})

    response = ScheduleViewSet.redirect_version(view, request, event="demo")

    assert seen["version"] == "1.0"
    assert response.status_code == 200
    assert response["Content-Type"].startswith("text/plain")
    assert response.content == b"https://example.org/api/events/demo/schedules/7/"

def test_v2_220_bb_03_missing_schedule_raises_404(monkeypatch):
    monkeypatch.setattr(schedule_views, "get_schedule", lambda event, version: None)
    view = SimpleNamespace(
        event=SimpleNamespace(slug="demo"),
        has_perm=lambda perm, obj: True,
    )
    request = _make_request({})

    with pytest.raises(Http404):
        ScheduleViewSet.redirect_version(view, request, event="demo")

def test_v2_220_bb_04_no_view_permission_raises_404(monkeypatch):
    monkeypatch.setattr(
        schedule_views, "get_schedule", lambda event, version: SimpleNamespace(pk=7)
    )
    view = SimpleNamespace(
        event=SimpleNamespace(slug="demo"),
        has_perm=lambda perm, obj: False,
    )
    request = _make_request({"version": "1.0"})

    with pytest.raises(Http404):
        ScheduleViewSet.redirect_version(view, request, event="demo")
```
