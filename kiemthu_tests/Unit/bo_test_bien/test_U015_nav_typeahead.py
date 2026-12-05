# U015 (nav_typeahead) — Bộ test Biên
import datetime as dt
import json
import pytest
from pretalx.orga.views.typeahead import nav_typeahead
from tests.factories import (
    EventFactory,
    OrganiserFactory,
    SpeakerFactory,
    SubmissionFactory,
    TeamFactory,
    UserFactory,
)
from tests.utils import make_orga_user
from django.contrib.messages.storage.fallback import FallbackStorage
from django.test import RequestFactory
from tests.factories import EventFactory
from tests.utils import SimpleSession, make_orga_user


_rf = RequestFactory()

def build_request(event, user, method="get", data=None, body=None, path="/", headers=None):
    """Request kèm session + message storage; body (dict/str) -> gửi dạng JSON thô."""
    kw = {"headers": headers} if headers else {}
    if body is not None:
        raw = body if isinstance(body, str) else json.dumps(body)
        request = getattr(_rf, method)(path, data=raw, content_type="application/json", **kw)
    else:
        request = getattr(_rf, method)(path, data=data or {}, **kw)
    request.event = event
    request.user = user
    request.session = SimpleSession()
    request._messages = FallbackStorage(request)
    return request

def msgs(request):
    names = {10: "debug", 20: "info", 25: "success", 30: "warning", 40: "error"}
    return [(names[m.level], str(m.message)) for m in request._messages._queued_messages]

@pytest.fixture
def event():
    return EventFactory()

@pytest.fixture
def orga(event):
    return make_orga_user(event)


BASE = dt.date(2026, 1, 1)

@pytest.fixture
def og():
    return OrganiserFactory(slug="og")

@pytest.fixture
def ulla(og):
    user = UserFactory(email="u@x.com", name="Ulla")
    TeamFactory(organiser=og, all_events=True).members.add(user)
    return user

def _events(og, n, **kwargs):
    return [EventFactory(organiser=og, date_from=BASE + dt.timedelta(days=i), **kwargs) for i in range(n)]

def _call(user, **params):
    resp = nav_typeahead(build_request(None, user, data=params))
    return resp, json.loads(resp.content)

def _types(data):
    return [r["type"] for r in data["results"]]

def _conf_events(og, n):
    return [EventFactory(organiser=og, slug=f"conf-{i}", date_from=BASE + dt.timedelta(days=i)) for i in range(n)]


@pytest.mark.django_db
@pytest.mark.parametrize('n, shown, more', [(5, 5, False)], ids=['U015-BB-10'])
def test_empty_query(og, ulla, n, shown, more):
    events = _events(og, n)
    resp, data = _call(ulla, query="") if n != 3 else _call(ulla)
    expected = [str(e.name) for e in sorted(events, key=lambda e: e.date_from, reverse=True)][:shown]
    assert resp.status_code == 200
    assert [r["name"] for r in data["results"]] == expected
    assert all("exact" not in r for r in data["results"])
    assert data["has_more_events"] is more and data["pagination"]["more"] is False


@pytest.mark.django_db
@pytest.mark.parametrize('params', [{'query': 'abc'}], ids=['U015-BB-11'])
def test_submission_found(og, ulla, params):
    (event,) = _events(og, 1)
    SubmissionFactory(event=event, title="abc talk")
    resp, data = _call(ulla, **params)
    assert any(r["type"] == "submission" and r["name"] == "Session abc talk" for r in data["results"])


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: page<1 không được kiểm tra -> slicing âm", strict=True)
def test_U015_BB_12(og, ulla):
    _events(og, 1, slug="conf-x")
    resp, _ = _call(ulla, query="conf", page=0)
    assert resp.status_code in (200, 400)


@pytest.mark.django_db
@pytest.mark.parametrize('total, more', [pytest.param(20, False, marks=pytest.mark.xfail(reason='NGHI LỖI: off-by-one total >= 20', strict=True))], ids=['U015-BB-13'])
def test_pagination_more(og, ulla, total, more):
    _conf_events(og, total)
    _, data = _call(ulla, query="conf", page=1)
    assert data["pagination"]["more"] is more
