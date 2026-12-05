# V2-221 (ScheduleViewSet.get_exporter) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django.http import Http404, HttpResponse

from pretalx.api.views import schedule as schedule_views
from pretalx.api.views.schedule import ScheduleViewSet

pytestmark = pytest.mark.unit


def test_v2_221_c2_branch_l228_true_raises_404(monkeypatch):
    """Nhánh L228->L229 (Đúng): response là None -> raise Http404."""
    monkeypatch.setattr(
        schedule_views,
        "get_schedule_exporter_content",
        lambda request, name, schedule: None,
    )
    view = SimpleNamespace(get_object=lambda: SimpleNamespace(pk=1))

    with pytest.raises(Http404):
        ScheduleViewSet.get_exporter(view, SimpleNamespace(), "ev", pk=1, name="none")


def test_v2_221_c2_branch_l228_false_returns_response(monkeypatch):
    """Nhánh L228->L230 (Sai): response hợp lệ -> return response."""
    expected = HttpResponse("ok")
    monkeypatch.setattr(
        schedule_views,
        "get_schedule_exporter_content",
        lambda request, name, schedule: expected,
    )
    view = SimpleNamespace(get_object=lambda: SimpleNamespace(pk=1))

    result = ScheduleViewSet.get_exporter(
        view, SimpleNamespace(), "ev", pk=1, name="schedule.json"
    )

    assert result is expected
