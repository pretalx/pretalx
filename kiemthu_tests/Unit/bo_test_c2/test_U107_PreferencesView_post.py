# U107 (PreferencesView.post) — Bộ test Hộp trắng (C2)
import json
from contextlib import nullcontext
from types import SimpleNamespace
import pytest
from django.db import transaction
from django.test import RequestFactory
from pretalx.orga.views import person as person_views
from pretalx.orga.views.person import PreferencesView, UserSettings


pytestmark = pytest.mark.unit

def _make_user_settings_view(monkeypatch, post_data=None, tokens_by_pk=None):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)
    monkeypatch.setattr(person_views, "scopes_disabled", lambda: nullcontext())

    recorded = {
        "success": [],
        "info": [],
        "error": [],
        "cancel": [],
        "log_action": [],
        "upgrade": [],
        "revoke": [],
    }
    monkeypatch.setattr(
        person_views.messages,
        "success",
        lambda req, msg: recorded["success"].append(str(msg)),
    )
    monkeypatch.setattr(
        person_views.messages,
        "info",
        lambda req, msg: recorded["info"].append(str(msg)),
    )
    monkeypatch.setattr(
        person_views.messages,
        "error",
        lambda req, msg: recorded["error"].append(str(msg)),
    )
    monkeypatch.setattr(
        person_views,
        "cancel_email_change",
        lambda user: recorded["cancel"].append(user),
    )
    monkeypatch.setattr(
        person_views,
        "upgrade_token",
        lambda tok: recorded["upgrade"].append(tok),
    )
    monkeypatch.setattr(
        person_views,
        "revoke_token",
        lambda tok: recorded["revoke"].append(tok),
    )

    tokens_map = tokens_by_pk or {}
    user = SimpleNamespace(
        pk=1,
        log_action=lambda action: recorded["log_action"].append(action),
        api_tokens=SimpleNamespace(
            filter=lambda pk: SimpleNamespace(first=lambda: tokens_map.get(pk))
        ),
    )
    request = RequestFactory().post("/orga/me/", post_data or {})
    request.user = user

    view = UserSettings()
    view.request = request
    monkeypatch.setattr(view, "get_success_url", lambda: "/orga/me/")
    monkeypatch.setattr(view, "get", lambda req, *a, **kw: "get-response")

    view.__dict__["login_form"] = SimpleNamespace(
        is_bound=False, is_valid=lambda: False, save=lambda: None, email_change_requested=False
    )
    view.__dict__["profile_form"] = SimpleNamespace(
        is_bound=False, is_valid=lambda: False, save=lambda: None
    )
    view.__dict__["token_form"] = SimpleNamespace(
        is_bound=False, is_valid=lambda: False, save=lambda: None
    )
    return view, recorded

class _DummyPreferences:
    def __init__(self):
        self.ops = []

    def clear(self, key, commit=True):
        self.ops.append(("clear", key, commit))

    def set(self, key, value, commit=True):
        self.ops.append(("set", key, value, commit))

    def save(self):
        self.ops.append(("save",))

def _post_preferences(body, prefs=None):
    prefs = prefs or _DummyPreferences()
    request = RequestFactory().post(
        "/orga/event/preferences/",
        data=body if isinstance(body, str) else json.dumps(body),
        content_type="application/json",
    )
    request.event = SimpleNamespace(slug="conf")
    request.user = SimpleNamespace(get_event_preferences=lambda event: prefs)
    return PreferencesView().post(request), prefs


def test_preferences_view_post_requires_table_name():
    resp, _ = _post_preferences({})
    assert resp.status_code == 400
    assert json.loads(resp.content) == {"error": "table_name is required"}


def test_preferences_view_post_reset():
    resp, prefs = _post_preferences({"table_name": "submissions", "reset": True})
    assert resp.status_code == 200
    assert json.loads(resp.content) == {"success": True}
    assert prefs.ops == [
        ("clear", "tables.submissions.columns", False),
        ("clear", "tables.submissions.ordering", True),
    ]


def test_preferences_view_post_validates_columns_and_ordering_types():
    resp1, _ = _post_preferences({"table_name": "t", "columns": "not-a-list"})
    assert resp1.status_code == 400
    assert json.loads(resp1.content) == {"error": "columns must be a list"}

    resp2, _ = _post_preferences({"table_name": "t", "ordering": "not-a-list"})
    assert resp2.status_code == 400
    assert json.loads(resp2.content) == {"error": "ordering must be a list"}


def test_preferences_view_post_sets_columns_and_ordering():
    resp, prefs = _post_preferences(
        {"table_name": "t", "columns": ["a", "b"], "ordering": ["-date"]}
    )
    assert resp.status_code == 200
    assert prefs.ops == [
        ("set", "tables.t.columns", ["a", "b"], False),
        ("set", "tables.t.ordering", ["-date"], False),
        ("save",),
    ]


def test_preferences_view_post_clears_empty_ordering_or_skips_none():
    resp1, prefs1 = _post_preferences({"table_name": "t", "ordering": []})
    assert resp1.status_code == 200
    assert prefs1.ops == [("clear", "tables.t.ordering", False), ("save",)]

    resp2, prefs2 = _post_preferences({"table_name": "t"})
    assert resp2.status_code == 200
    assert prefs2.ops == [("save",)]
