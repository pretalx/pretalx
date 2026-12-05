# V2-220 (ScheduleViewSet.redirect_version) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django.http import Http404, HttpResponse

from pretalx.api.views import schedule as schedule_views
from pretalx.api.views.schedule import ScheduleViewSet

pytestmark = pytest.mark.unit


def _make_request(query_params):
    return SimpleNamespace(
        query_params=query_params,
        build_absolute_uri=lambda path: f"https://testserver{path}",
    )


def test_v2_220_c2_branch_l150_true_no_schedule(monkeypatch):
    """Nhánh L150->L151 (Đúng): schedule là None -> raise Http404."""
    monkeypatch.setattr(schedule_views, "get_schedule", lambda event, version: None)
    view = SimpleNamespace(
        event=SimpleNamespace(slug="ev"),
        has_perm=lambda perm, obj: True,
    )

    with pytest.raises(Http404):
        ScheduleViewSet.redirect_version(view, _make_request({"version": "v1"}), "ev")


def test_v2_220_c2_branch_l150_true_no_perm(monkeypatch):
    """Nhánh L150->L151 (Đúng): schedule tồn tại nhưng has_perm=False -> raise Http404."""
    monkeypatch.setattr(
        schedule_views, "get_schedule", lambda event, version: SimpleNamespace(pk=3)
    )
    view = SimpleNamespace(
        event=SimpleNamespace(slug="ev"),
        has_perm=lambda perm, obj: False,
    )

    with pytest.raises(Http404):
        ScheduleViewSet.redirect_version(view, _make_request({"latest": "true"}), "ev")


def test_v2_220_c2_branch_l150_false_returns_url(monkeypatch):
    """Nhánh L150->L152 (Sai): schedule hợp lệ và có quyền xem -> trả HttpResponse text/plain."""
    monkeypatch.setattr(
        schedule_views, "get_schedule", lambda event, version: SimpleNamespace(pk=9)
    )
    monkeypatch.setattr(
        schedule_views,
        "reverse",
        lambda name, kwargs: f"/api/events/{kwargs['event']}/schedules/{kwargs['pk']}/",
    )
    view = SimpleNamespace(
        event=SimpleNamespace(slug="ev"),
        has_perm=lambda perm, obj: True,
    )

    resp = ScheduleViewSet.redirect_version(
        view, _make_request({"latest": "1"}), event="ev"
    )

    assert isinstance(resp, HttpResponse)
    assert resp.content == b"https://testserver/api/events/ev/schedules/9/"
    assert resp["Content-Type"].startswith("text/plain")
