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

from .conftest import build_request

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


@pytest.mark.django_db
@pytest.mark.parametrize("n, shown, more", [(3, 3, False), (5, 5, False), (6, 5, True), (4, 4, False)],
                         ids=["U015-BB-01", "U015-BB-10", "U015-BB-14", "U015-BB-15"])
def test_empty_query(og, ulla, n, shown, more):
    events = _events(og, n)
    resp, data = _call(ulla, query="") if n != 3 else _call(ulla)
    expected = [str(e.name) for e in sorted(events, key=lambda e: e.date_from, reverse=True)][:shown]
    assert resp.status_code == 200
    assert [r["name"] for r in data["results"]] == expected
    assert all("exact" not in r for r in data["results"])
    assert data["has_more_events"] is more and data["pagination"]["more"] is False


@pytest.mark.django_db
@pytest.mark.parametrize("query", ["a", "ab"], ids=["U015-BB-02", "U015-BB-16"])
def test_short_query(og, ulla, query):
    (event,) = _events(og, 1)
    SubmissionFactory(event=event, title="abc talk").speakers.add(SpeakerFactory(event=event))
    resp, data = _call(ulla, query=query)
    assert "submission" not in _types(data) and "speaker" not in _types(data)


@pytest.mark.django_db
@pytest.mark.parametrize("params", [{"query": "abc", "page": 1}, {"query": "abc"}], ids=["U015-BB-03", "U015-BB-11"])
def test_submission_found(og, ulla, params):
    (event,) = _events(og, 1)
    SubmissionFactory(event=event, title="abc talk")
    resp, data = _call(ulla, **params)
    assert any(r["type"] == "submission" and r["name"] == "Session abc talk" for r in data["results"])


@pytest.mark.django_db
def test_U015_BB_04(og, ulla):
    resp, data = _call(ulla, query="ulla", organiser=og.pk, page="x")
    assert resp.status_code == 200
    assert data["results"][0] == {"type": "user", "name": str(ulla), "url": "/orga/me"}
    orga_items = [r for r in data["results"] if r["type"] == "organiser" and r["name"] == str(og.name)]
    assert len(orga_items) == 1 and data["results"][1] == orga_items[0]


@pytest.mark.django_db
def test_U015_BB_05(og, ulla):
    admin = UserFactory(is_administrator=True)
    UserFactory(email="zed@x.com")
    _, data = _call(admin, query="zed")
    items = [r for r in data["results"] if r["type"] == "user.admin"]
    assert any(r["email"] == "zed@x.com" and r["name"].startswith("User ") for r in items)
    _, data = _call(ulla, query="zed")
    assert "user.admin" not in _types(data)


@pytest.mark.django_db
def test_U015_BB_06(og):
    (event,) = _events(og, 1)
    reviewer = make_orga_user(event, is_reviewer=True, can_change_submissions=False)
    SubmissionFactory(event=event, title="abc talk")
    _, data = _call(reviewer, query="abc")
    assert "submission" not in _types(data)


@pytest.mark.django_db
def test_U015_BB_07(og, ulla):
    conf = EventFactory(organiser=og, slug="conf24", date_from=BASE)
    EventFactory(organiser=og, slug="conf24-extra", date_from=BASE + dt.timedelta(days=5))
    _, data = _call(ulla, query="conf24")
    assert data["results"][0]["type"] == "event" and data["results"][0]["url"] == conf.orga_urls.base
    assert all("exact" not in r for r in data["results"])


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: query non-ASCII bị json.dumps escape trước khi tìm", strict=True)
def test_U015_BB_08(og, ulla):
    EventFactory(organiser=og, name="Café Conf")
    _, data = _call(ulla, query="Café")
    assert any(r["name"] == "Café Conf" for r in data["results"])


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: organiser không được ép kiểu/validate -> ValueError", strict=True)
def test_U015_BB_09(og, ulla):
    resp, _ = _call(ulla, query="ulla", organiser="abc")
    assert resp.status_code == 200


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: page<1 không được kiểm tra -> slicing âm", strict=True)
def test_U015_BB_12(og, ulla):
    _events(og, 1, slug="conf-x")
    resp, _ = _call(ulla, query="conf", page=0)
    assert resp.status_code in (200, 400)


@pytest.mark.django_db
def test_U015_BB_17(og, ulla):
    (event,) = _events(og, 1)
    sub = SubmissionFactory(event=event, title="abcd talk")
    sub.speakers.add(SpeakerFactory(event=event, name="abcd"))
    _, data = _call(ulla, query="abcd")
    assert "submission" in _types(data)
    assert any(r["type"] == "speaker" and r["name"] == "Speaker abcd" for r in data["results"])


def _conf_events(og, n):
    return [EventFactory(organiser=og, slug=f"conf-{i}", date_from=BASE + dt.timedelta(days=i)) for i in range(n)]


@pytest.mark.django_db
def test_U015_BB_18(og, ulla):
    events = _conf_events(og, 25)
    _, data = _call(ulla, query="conf", page=2)
    expected = [e.orga_urls.base for e in sorted(events, key=lambda e: e.date_from, reverse=True)[20:25]]
    assert [r["url"] for r in data["results"] if r["type"] == "event"] == expected


@pytest.mark.django_db
@pytest.mark.parametrize(
    "total, more",
    [
        pytest.param(20, False, marks=pytest.mark.xfail(reason="NGHI LỖI: off-by-one total >= 20", strict=True)),
        (19, False),
        (21, True),
    ],
    ids=["U015-BB-13", "U015-BB-19", "U015-BB-20"],
)
def test_pagination_more(og, ulla, total, more):
    _conf_events(og, total)
    _, data = _call(ulla, query="conf", page=1)
    assert data["pagination"]["more"] is more
