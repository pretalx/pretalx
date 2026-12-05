"""V2-220 (ScheduleViewSet.redirect_version) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `request.query_params` (`latest`, `version`), Trạng thái lịch & quyền xem (`schedule`, `self.has_perm("view", schedule)`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-220 (ScheduleViewSet.redirect_version) — Bộ test Hộp đen (Phân hoạch)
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
