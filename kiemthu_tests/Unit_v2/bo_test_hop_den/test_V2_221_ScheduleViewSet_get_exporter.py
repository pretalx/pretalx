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
