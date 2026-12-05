# U225 (ScheduleMixin.get_object) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from django.views.generic import TemplateView
from pretalx.agenda.views.schedule import ScheduleMixin, ScheduleView


pytestmark = pytest.mark.unit

class _DummyScheduleQuery:
    def __init__(self, result=None, error=None):
        self._result = result
        self._error = error
        self.filter_kwargs = None
        self.selected_related = None

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        if self._error is not None:
            raise self._error
        return self

    def select_related(self, *fields):
        self.selected_related = fields
        return self

    def first(self):
        return self._result

def _make_mixin(version=None, schedules_query=None, current_schedule=None):
    event = SimpleNamespace(
        schedules=schedules_query or _DummyScheduleQuery(),
        current_schedule=current_schedule,
    )
    mixin = ScheduleMixin()
    mixin.kwargs = {"version": version} if version is not None else {}
    mixin.request = SimpleNamespace(event=event)
    return mixin, event

def _make_schedule_view(monkeypatch):
    calls = []
    view = ScheduleView()
    urls = SimpleNamespace(
        frab_xml=SimpleNamespace(full=lambda: "https://example.com/schedule.xml"),
        frab_json=SimpleNamespace(full=lambda: "https://example.com/schedule.json"),
    )
    view.request = SimpleNamespace(event=SimpleNamespace(urls=urls))

    def fake_template_get(self, request, **kwargs):
        calls.append(("html", kwargs))
        return "html-response"

    def fake_get_text(request, **kwargs):
        calls.append(("text", kwargs))
        return "text-response"

    monkeypatch.setattr(TemplateView, "get", fake_template_get)
    monkeypatch.setattr(view, "get_text", fake_get_text)
    return view, calls


def test_schedule_mixin_get_object_falls_back_when_version_not_found():
    current_schedule = SimpleNamespace(name="current", event=None)
    mixin, event = _make_mixin(
        version="missing",
        schedules_query=_DummyScheduleQuery(result=None),
        current_schedule=current_schedule,
    )

    result = mixin.get_object()

    assert result is current_schedule
    assert result.event is event


def test_schedule_mixin_get_object_returns_none_without_version_or_current():
    mixin, _ = _make_mixin(version=None, current_schedule=None)

    assert mixin.get_object() is None
