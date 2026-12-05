# U170 (EventLive.post) — Bộ test Hộp trắng (C2)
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
