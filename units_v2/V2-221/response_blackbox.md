# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-221` (`ScheduleViewSet.get_exporter`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/views/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_221_ScheduleViewSet_get_exporter.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Name / kết quả get_schedule_exporter_content(request, name, schedule) | P1: exporter hợp lệ, get_schedule_exporter_content trả về HttpResponse truthy → trả về response | P2: exporter không tồn tại hoặc không có nội dung (get_schedule_exporter_content trả về None) → Http404 |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-221-BB-01` | Phân hoạch | name / kết quả exporter: P1 | self.get_object() trả về schedule; get_schedule_exporter_content trả về HttpResponse("ics-data") | get_exporter(request, event="demo", pk=1, name="schedule.ics") | Trả về đúng đối tượng HttpResponse("ics-data") | Đúng như kết quả mong đợi | **Pass** |
| `V2-221-BB-02` | Phân hoạch | name / kết quả exporter: P2 | self.get_object() trả về schedule; get_schedule_exporter_content trả về None | get_exporter(request, event="demo", pk=1, name="unknown") | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_221_ScheduleViewSet_get_exporter.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_221_ScheduleViewSet_get_exporter.py
"""V2-221 (ScheduleViewSet.get_exporter) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): name / kết quả get_schedule_exporter_content(request, name, schedule)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.http import Http404, HttpResponse

from pretalx.api.views import schedule as schedule_views

from pretalx.api.views.schedule import ScheduleViewSet

pytestmark = pytest.mark.unit

def test_v2_221_bb_01_valid_exporter_returns_response(monkeypatch):
    fake_schedule = SimpleNamespace(pk=1)
    expected = HttpResponse("ics-data", content_type="text/calendar")
    seen = {}

    def fake_get_content(request, name, schedule):
        seen["args"] = (request, name, schedule)
        return expected

    monkeypatch.setattr(
        schedule_views, "get_schedule_exporter_content", fake_get_content
    )
    view = SimpleNamespace(get_object=lambda: fake_schedule)
    request = SimpleNamespace()

    result = ScheduleViewSet.get_exporter(
        view, request, event="demo", pk=1, name="schedule.ics"
    )

    assert result is expected
    assert seen["args"] == (request, "schedule.ics", fake_schedule)

def test_v2_221_bb_02_missing_exporter_raises_404(monkeypatch):
    fake_schedule = SimpleNamespace(pk=1)
    monkeypatch.setattr(
        schedule_views,
        "get_schedule_exporter_content",
        lambda request, name, schedule: None,
    )
    view = SimpleNamespace(get_object=lambda: fake_schedule)

    with pytest.raises(Http404):
        ScheduleViewSet.get_exporter(
            view, SimpleNamespace(), event="demo", pk=1, name="unknown"
        )
```
