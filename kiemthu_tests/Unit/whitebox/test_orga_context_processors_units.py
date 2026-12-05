from types import SimpleNamespace

import pytest
from django.test import RequestFactory

from pretalx.orga import context_processors

pytestmark = pytest.mark.unit


class _DummySession(dict):
    def __init__(self, *args, session_key="parent-key", **kwargs):
        super().__init__(*args, **kwargs)
        self.session_key = session_key


class _DummySessionStore(dict):
    def __init__(self, *, existing_keys=None, created_key="child-created"):
        super().__init__()
        self._existing_keys = set(existing_keys or [])
        self._created_key = created_key
        self.created = False
        self.session_key = None

    def exists(self, key):
        return key in self._existing_keys

    def create(self):
        self.created = True
        self.session_key = self._created_key


def test_orga_events_returns_empty_outside_orga_path():
    request = RequestFactory().get("/agenda/")

    assert context_processors.orga_events(request) == {}


def test_orga_events_returns_settings_only_when_unauthenticated():
    request = RequestFactory().get("/orga/")
    request.user = SimpleNamespace(is_authenticated=False)

    result = context_processors.orga_events(request)

    assert list(result.keys()) == ["settings"]


def test_orga_events_collects_nav_global_without_event(monkeypatch):
    request = RequestFactory().get("/orga/")
    request.user = SimpleNamespace(is_authenticated=True)
    monkeypatch.setattr(
        context_processors,
        "collect_signal",
        lambda sig, kwargs: [{"label": "Events"}, None],
    )

    result = context_processors.orga_events(request)

    assert result["nav_global"] == [{"label": "Events"}]
    assert "nav_event" not in result


def test_orga_events_populates_event_nav_and_skips_child_session_without_custom_domain(
    monkeypatch,
):
    request = RequestFactory().get("/orga/event/settings/")
    request.user = SimpleNamespace(is_authenticated=True, has_perm=lambda p, e: False)
    request.event = SimpleNamespace(pk=1, custom_domain=None, is_public=True)

    monkeypatch.setattr(
        context_processors.nav_event,
        "send_robust",
        lambda event, request=None: [
            (None, [{"label": "Dashboard"}]),
            (None, None),
            (None, "not-a-list"),
        ],
    )
    monkeypatch.setattr(
        context_processors,
        "collect_signal",
        lambda sig, kwargs: [{"url": "/orga/event/settings/"}],
    )
    monkeypatch.setattr(
        context_processors.html_head,
        "send_robust",
        lambda event, request=None: [],
    )
    monkeypatch.setattr(
        context_processors,
        "join_html_responses",
        lambda responses: "<meta>",
    )

    result = context_processors.orga_events(request)

    assert result["nav_event"] == [{"label": "Dashboard"}]
    assert result["nav_settings"] == [{"url": "/orga/event/settings/"}]
    assert result["nav_settings_expanded"] is True
    assert result["html_head"] == "<meta>"
    assert "new_session" not in result
    assert result["pagination_sizes"] == [50, 100, 250]


def test_orga_events_creates_child_session_for_private_custom_domain_with_perm(
    monkeypatch,
):
    request = RequestFactory().get("/orga/event/")
    request.user = SimpleNamespace(
        is_authenticated=True,
        has_perm=lambda perm, event: perm == "event.view_event",
    )
    request.event = SimpleNamespace(pk=7, custom_domain="https://conf.test", is_public=False)
    request.session = _DummySession(session_key="parent-123")
    store = _DummySessionStore(existing_keys=set(), created_key="child-999")

    monkeypatch.setattr(context_processors.nav_event, "send_robust", lambda e, request=None: [])
    monkeypatch.setattr(context_processors, "collect_signal", lambda s, k: [])
    monkeypatch.setattr(context_processors.html_head, "send_robust", lambda e, request=None: [])
    monkeypatch.setattr(context_processors, "join_html_responses", lambda r: "")
    monkeypatch.setattr(context_processors, "SessionStore", lambda: store)

    result = context_processors.orga_events(request)

    assert store.created is True
    assert store["pretalx_event_access_7"] == "parent-123"
    assert result["new_session"] == "child-999"
    assert request.session["child_session_7"] == "child-999"


def test_orga_events_reuses_existing_child_session_when_store_has_key(monkeypatch):
    request = RequestFactory().get("/orga/event/")
    request.user = SimpleNamespace(
        is_authenticated=True,
        has_perm=lambda perm, event: perm == "schedule.orga_view_schedule",
    )
    request.event = SimpleNamespace(pk=7, custom_domain="https://conf.test", is_public=True)
    request.session = _DummySession({"child_session_7": "existing-child"})
    store = _DummySessionStore(existing_keys={"existing-child"})

    monkeypatch.setattr(context_processors.nav_event, "send_robust", lambda e, request=None: [])
    monkeypatch.setattr(context_processors, "collect_signal", lambda s, k: [])
    monkeypatch.setattr(context_processors.html_head, "send_robust", lambda e, request=None: [])
    monkeypatch.setattr(context_processors, "join_html_responses", lambda r: "")
    monkeypatch.setattr(context_processors, "SessionStore", lambda: store)

    result = context_processors.orga_events(request)

    assert store.created is False
    assert result["new_session"] == "existing-child"


def test_orga_events_skips_child_session_without_required_permissions(monkeypatch):
    request = RequestFactory().get("/orga/event/")
    request.user = SimpleNamespace(
        is_authenticated=True,
        has_perm=lambda perm, event: False,
    )
    request.event = SimpleNamespace(pk=7, custom_domain="https://conf.test", is_public=False)

    monkeypatch.setattr(context_processors.nav_event, "send_robust", lambda e, request=None: [])
    monkeypatch.setattr(context_processors, "collect_signal", lambda s, k: [])
    monkeypatch.setattr(context_processors.html_head, "send_robust", lambda e, request=None: [])
    monkeypatch.setattr(context_processors, "join_html_responses", lambda r: "")

    result = context_processors.orga_events(request)

    assert "new_session" not in result
