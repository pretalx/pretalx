"""V2-221 (ScheduleViewSet.get_exporter) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `name` / kết quả `get_schedule_exporter_content(request, name, schedule)` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-221 (ScheduleViewSet.get_exporter) — Bộ test Hộp đen (Phân hoạch)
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
