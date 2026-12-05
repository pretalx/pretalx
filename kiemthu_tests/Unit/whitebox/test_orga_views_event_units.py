from types import SimpleNamespace

import pytest
from django.db import transaction
from django.test import RequestFactory

from pretalx.orga.views import event as event_views
from pretalx.orga.views.event import EventLive, EventReviewSettings

pytestmark = pytest.mark.unit


def _make_event_live_request(action, is_public):
    request = RequestFactory().post("/orga/event/live/", {"action": action})
    request.user = SimpleNamespace(pk=1)
    request.event = SimpleNamespace(
        is_public=is_public,
        orga_urls=SimpleNamespace(base="/orga/event/"),
    )
    return request


def test_event_live_post_activate_already_public(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)
    recorded = []
    monkeypatch.setattr(
        event_views.messages, "success", lambda req, msg: recorded.append(str(msg))
    )
    request = _make_event_live_request("activate", is_public=True)

    response = EventLive().post(request)

    assert response.status_code == 302
    assert response.url == "/orga/event/"
    assert recorded == ["This event was already live."]


def test_event_live_post_activate_with_exceptions(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)
    errors = []
    monkeypatch.setattr(
        event_views.messages, "error", lambda req, msg: errors.append(str(msg))
    )
    monkeypatch.setattr(
        event_views,
        "activate_event",
        lambda event, user, request: (["**Error 1**", "Error 2"], []),
    )
    monkeypatch.setattr(
        event_views, "render_markdown", lambda text: f"<p>{text}</p>"
    )
    request = _make_event_live_request("activate", is_public=False)

    response = EventLive().post(request)

    assert response.status_code == 302
    assert response.url == "/orga/event/"
    assert errors == ["<p>**Error 1**</p>\n<p>Error 2</p>"]


def test_event_live_post_activate_success_with_extra_messages(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)
    successes = []
    monkeypatch.setattr(
        event_views.messages, "success", lambda req, msg: successes.append(str(msg))
    )
    monkeypatch.setattr(
        event_views,
        "activate_event",
        lambda event, user, request: ([], ["Extra 1", "Extra 2"]),
    )
    request = _make_event_live_request("activate", is_public=False)

    response = EventLive().post(request)

    assert response.status_code == 302
    assert successes == ["This event is now public.", "Extra 1", "Extra 2"]


def test_event_live_post_deactivate_already_hidden(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)
    successes = []
    monkeypatch.setattr(
        event_views.messages, "success", lambda req, msg: successes.append(str(msg))
    )
    request = _make_event_live_request("deactivate", is_public=False)

    response = EventLive().post(request)

    assert response.status_code == 302
    assert successes == ["This event was already hidden."]


def test_event_live_post_deactivate_public_event(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)
    successes = []
    deactivated = []
    monkeypatch.setattr(
        event_views.messages, "success", lambda req, msg: successes.append(str(msg))
    )
    monkeypatch.setattr(
        event_views,
        "deactivate_event",
        lambda event, user: deactivated.append((event, user)),
    )
    request = _make_event_live_request("deactivate", is_public=True)

    response = EventLive().post(request)

    assert response.status_code == 302
    assert deactivated == [(request.event, request.user)]
    assert successes == ["This event is now hidden."]


@pytest.mark.parametrize("method", ("GET", "POST"))
def test_event_review_settings_scores_formset(monkeypatch, method):
    captured = {}

    class DummyQuery:
        def select_related(self, *fields):
            captured["select_related"] = fields
            return self

        def prefetch_related(self, *fields):
            captured["prefetch_related"] = fields
            return "dummy-queryset"

    def fake_filter(**kwargs):
        captured["filter"] = kwargs
        return DummyQuery()

    class DummyFormsetClass:
        def __call__(self, data, queryset, event, prefix):
            captured["formset_call"] = (data, queryset, event, prefix)
            return "formset-instance"

    def fake_inlineformset_factory(*args, **kwargs):
        captured["factory"] = (args, kwargs)
        return DummyFormsetClass()

    monkeypatch.setattr(
        event_views.ReviewScoreCategory.objects, "filter", fake_filter
    )
    monkeypatch.setattr(
        event_views, "inlineformset_factory", fake_inlineformset_factory
    )

    event = SimpleNamespace(pk=10)
    if method == "POST":
        request = RequestFactory().post("/orga/settings/review/", {"scores-TOTAL_FORMS": "0"})
    else:
        request = RequestFactory().get("/orga/settings/review/")
    request.event = event

    view = EventReviewSettings()
    view.request = request

    result = view.scores_formset

    assert result == "formset-instance"
    assert captured["filter"] == {"event": event}
    assert captured["select_related"] == ("event",)
    assert captured["prefetch_related"] == ("scores",)
    expected_data = request.POST if method == "POST" else None
    assert captured["formset_call"] == (expected_data, "dummy-queryset", event, "scores")
