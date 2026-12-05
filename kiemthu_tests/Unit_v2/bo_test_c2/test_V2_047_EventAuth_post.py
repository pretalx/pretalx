# V2-047 (EventAuth.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import PermissionDenied, SuspiciousOperation
from pretalx.cfp.views import auth as auth_module
from pretalx.cfp.views.auth import EventAuth

pytestmark = pytest.mark.unit


def _make_request(post_data, event_pk=1):
    event = SimpleNamespace(
        pk=event_pk,
        urls=SimpleNamespace(base="/base/", schedule="/sched/"),
        cfp=SimpleNamespace(urls=SimpleNamespace(public="/cfp/")),
        wip_schedule=SimpleNamespace(urls=SimpleNamespace(public="/wip/")),
    )
    return SimpleNamespace(POST=post_data, event=event, session={})


def _patch_store(monkeypatch, mapping):
    class _Store:
        def __init__(self, key):
            self.key = key

        def load(self):
            val = mapping[self.key]
            if isinstance(val, Exception):
                raise val
            return val

    monkeypatch.setattr(auth_module, "SessionStore", _Store)


def test_c2_store_load_except(monkeypatch):
    _patch_store(monkeypatch, {"s1": SuspiciousOperation("corrupt")})
    with pytest.raises(PermissionDenied):
        EventAuth.post(_make_request({"session": "s1"}))


def test_c2_parent_load_except(monkeypatch):
    _patch_store(
        monkeypatch,
        {"s1": {"pretalx_event_access_1": "p1"}, "p1": KeyError("bad")},
    )
    with pytest.raises(PermissionDenied):
        EventAuth.post(_make_request({"session": "s1"}))


def test_c2_missing_child_session_raises(monkeypatch):
    # L168->L169 (True)
    _patch_store(
        monkeypatch,
        {"s1": {"pretalx_event_access_1": "p1"}, "p1": {}},
    )
    with pytest.raises(PermissionDenied):
        EventAuth.post(_make_request({"session": "s1"}))


def test_c2_no_target_redirects_base(monkeypatch):
    # L168->L171 (False), L173->L181 (False)
    _patch_store(
        monkeypatch,
        {"s1": {"pretalx_event_access_1": "p1"}, "p1": {"child_session_1": True}},
    )
    req = _make_request({"session": "s1"})
    resp = EventAuth.post(req)
    assert resp.url == "/base/"
    assert req.session["pretalx_event_access_1"] == "p1"


@pytest.mark.parametrize(
    ("target", "expected_url"),
    [
        ("cfp", "/cfp/"),              # L173->L174 (T), L175->L176 (match)
        ("schedule", "/sched/"),       # L175->L177 (no), L177->L178 (match)
        ("wip_schedule", "/wip/"),     # L177->L179 (no), L179->L180 (match)
        ("unknown", "/base/"),         # L179->L181 (no)
    ],
)
def test_c2_target_match_cases(monkeypatch, target, expected_url):
    _patch_store(
        monkeypatch,
        {"s1": {"pretalx_event_access_1": "p1"}, "p1": {"child_session_1": True}},
    )
    resp = EventAuth.post(_make_request({"session": "s1", "target": target}))
    assert resp.url == expected_url
