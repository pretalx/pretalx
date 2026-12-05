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


def test_schedule_mixin_get_object_returns_matching_version_schedule():
    versioned_schedule = SimpleNamespace(name="v1", event=None)
    current_schedule = SimpleNamespace(name="current", event=None)
    query = _DummyScheduleQuery(result=versioned_schedule)
    mixin, event = _make_mixin(
        version="v1",
        schedules_query=query,
        current_schedule=current_schedule,
    )

    result = mixin.get_object()

    assert result is versioned_schedule
    assert result.event is event
    assert query.filter_kwargs == {"version__iexact": "v1"}
    assert query.selected_related == ("event",)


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


def test_schedule_mixin_get_object_suppresses_query_exception():
    current_schedule = SimpleNamespace(name="current", event=None)
    mixin, event = _make_mixin(
        version="broken",
        schedules_query=_DummyScheduleQuery(error=RuntimeError("boom")),
        current_schedule=current_schedule,
    )

    result = mixin.get_object()

    assert result is current_schedule
    assert result.event is event


def test_schedule_mixin_get_object_returns_none_without_version_or_current():
    mixin, _ = _make_mixin(version=None, current_schedule=None)

    assert mixin.get_object() is None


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


@pytest.mark.parametrize(
    "accept_header",
    (None, "", " */* ", "text/plain"),
)
def test_schedule_view_get_returns_text_for_empty_wildcard_or_plain_accept(
    monkeypatch, accept_header
):
    view, calls = _make_schedule_view(monkeypatch)
    headers = {"HTTP_ACCEPT": accept_header} if accept_header is not None else {}
    request = RequestFactory().get("/schedule/", **headers)

    result = view.get(request, version="v1")

    assert result == "text-response"
    assert calls == [("text", {"version": "v1"})]


@pytest.mark.parametrize(
    ("is_html_export", "accept_header"),
    (
        (True, "text/plain"),
        (False, "text/html"),
        (False, "application/octet-stream"),
    ),
)
def test_schedule_view_get_delegates_to_super_for_export_html_or_fallback(
    monkeypatch, is_html_export, accept_header
):
    view, calls = _make_schedule_view(monkeypatch)
    view.is_html_export = is_html_export
    request = RequestFactory().get("/schedule/", HTTP_ACCEPT=accept_header)

    result = view.get(request, page="1")

    assert result == "html-response"
    assert calls == [("html", {"page": "1"})]


@pytest.mark.parametrize(
    ("accept_header", "expected_url"),
    (
        ("application/xml", "https://example.com/schedule.xml"),
        ("text/xml", "https://example.com/schedule.xml"),
        ("application/json", "https://example.com/schedule.json"),
    ),
)
def test_schedule_view_get_redirects_for_export_accept_headers(
    monkeypatch, accept_header, expected_url
):
    view, calls = _make_schedule_view(monkeypatch)
    request = RequestFactory().get("/schedule/", HTTP_ACCEPT=accept_header)

    response = view.get(request)

    assert response.status_code == 303
    assert response["Location"] == expected_url
    assert calls == []
