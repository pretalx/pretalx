# U085 (widget_data) — Bộ test Hộp trắng (C2)
import json
from types import SimpleNamespace
import pytest
from django.http import Http404
from django.test import RequestFactory
from pretalx.agenda.views import widget as widget_views


pytestmark = pytest.mark.unit

class _DummyScheduleQuery:
    def __init__(self, result=None):
        self._result = result
        self.filter_kwargs = None

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        return self

    def first(self):
        return self._result

def _call_widget_data(monkeypatch, request, event, version=None):
    monkeypatch.setattr(widget_views, "is_widget_visible", lambda *args: False)
    return widget_views.widget_data(request, event, version=version)


def test_widget_data_options_returns_cors_preflight(monkeypatch):
    request = RequestFactory().options("/event/widgets/schedule.json")
    request.event = SimpleNamespace()

    response = _call_widget_data(monkeypatch, request, request.event)

    assert response.status_code == 200
    assert json.loads(response.content) == {}
    assert response["Access-Control-Allow-Origin"] == "*"
    assert response["Access-Control-Allow-Headers"] == "authorization,content-type"


def test_widget_data_raises_404_without_widget_permission(monkeypatch):
    request = RequestFactory().get("/event/widgets/schedule.json")
    request.event = SimpleNamespace()
    monkeypatch.setattr(widget_views, "has_event_access_perm", lambda *args: False)

    with pytest.raises(Http404):
        _call_widget_data(monkeypatch, request, request.event)


def test_widget_data_wip_raises_404_without_orga_permission(monkeypatch):
    request = RequestFactory().get("/event/widgets/schedule.json?v=wip")
    request.event = SimpleNamespace()

    def fake_perm(req, perm, event):
        return perm == "schedule.view_widget_schedule"

    monkeypatch.setattr(widget_views, "has_event_access_perm", fake_perm)

    with pytest.raises(Http404):
        _call_widget_data(monkeypatch, request, request.event)


def test_widget_data_wip_uses_wip_schedule_and_all_talks(monkeypatch):
    wip_schedule = SimpleNamespace(version=None)
    request = RequestFactory().get("/event/widgets/schedule.json")
    request.event = SimpleNamespace(wip_schedule=wip_schedule, current_schedule=None)
    calls = []

    monkeypatch.setattr(widget_views, "has_event_access_perm", lambda *args: True)

    def fake_build_widget_data(schedule, all_talks=False):
        calls.append((schedule, all_talks))
        return {"talks": ["a"]}

    monkeypatch.setattr(widget_views, "build_widget_data", fake_build_widget_data)

    response = _call_widget_data(monkeypatch, request, request.event, version="wip")

    assert response.status_code == 200
    assert json.loads(response.content) == {"talks": ["a"]}
    assert response["Access-Control-Allow-Origin"] == "*"
    assert response["Access-Control-Allow-Headers"] == "authorization,content-type"
    assert calls == [(wip_schedule, True)]


def test_widget_data_without_version_falls_back_to_current_schedule(monkeypatch):
    current_schedule = SimpleNamespace(version="2.0")
    request = RequestFactory().get("/event/widgets/schedule.json")
    request.event = SimpleNamespace(current_schedule=current_schedule)
    calls = []

    monkeypatch.setattr(widget_views, "has_event_access_perm", lambda *args: True)
    monkeypatch.setattr(
        widget_views,
        "build_widget_data",
        lambda schedule, all_talks=False: calls.append((schedule, all_talks)) or {"v": "2.0"},
    )

    response = _call_widget_data(monkeypatch, request, request.event)

    assert response.status_code == 200
    assert calls == [(current_schedule, False)]


def test_widget_data_raises_404_when_no_schedule_found(monkeypatch):
    request = RequestFactory().get("/event/widgets/schedule.json")
    request.event = SimpleNamespace(
        schedules=_DummyScheduleQuery(result=None),
        current_schedule=None,
    )
    monkeypatch.setattr(widget_views, "has_event_access_perm", lambda *args: True)

    with pytest.raises(Http404):
        _call_widget_data(monkeypatch, request, request.event, version="missing")
