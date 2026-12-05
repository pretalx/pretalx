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
