import json
from types import SimpleNamespace

import pytest
from django.test import RequestFactory

from pretalx.orga.views import typeahead as typeahead_views
from pretalx.orga.views.typeahead import nav_typeahead

pytestmark = pytest.mark.unit


class _DummyQuerySet:
    def __init__(self, items=None, total=None):
        self._items = list(items) if items is not None else []
        self._total = total

    def filter(self, *args, **kwargs):
        return self

    def select_related(self, *args):
        return self

    def order_by(self, *args):
        return self

    def annotate(self, **kwargs):
        return self

    def clone(self):
        return self

    def exists(self):
        return self

    def first(self):
        return self._items[0] if self._items else None

    def count(self):
        return self._total if self._total is not None else len(self._items)

    def __getitem__(self, item):
        return self._items[item]

    def __iter__(self):
        return iter(self._items)


class _DummyManager:
    def __init__(self, queryset=None, empty=None):
        self._queryset = queryset or _DummyQuerySet()
        self._empty = empty or _DummyQuerySet()

    def filter(self, *args, **kwargs):
        return self._queryset

    def none(self):
        return self._empty


def _make_user(
    *,
    email="ada@example.com",
    name="Ada Lovelace",
    is_administrator=False,
    events=None,
    submission_events=None,
):
    return SimpleNamespace(
        email=email,
        name=name,
        is_administrator=is_administrator,
        teams=SimpleNamespace(values_list=lambda *args, **kwargs: [1]),
        get_events_with_any_permission=lambda: _DummyQuerySet(events or []),
        get_events_for_permission=lambda **kwargs: submission_events or [],
    )


def test_nav_typeahead_empty_query_with_more_than_five_events(monkeypatch):
    rf = RequestFactory()
    events = [SimpleNamespace(pk=i) for i in range(6)]
    request = rf.get("/orga/nav/typeahead/", {"query": ""})
    request.user = _make_user(events=events)
    monkeypatch.setattr(
        typeahead_views,
        "serialize_event",
        lambda event, query="": {"id": event.pk, "exact": True},
    )

    response = nav_typeahead(request)

    data = json.loads(response.content)
    assert response.status_code == 200
    assert len(data["results"]) == 5
    assert all("exact" not in item for item in data["results"])
    assert data["has_more_events"] is True
    assert data["pagination"] == {"more": False}


def test_nav_typeahead_empty_query_with_no_events():
    rf = RequestFactory()
    request = rf.get("/orga/nav/typeahead/")
    request.user = _make_user(events=[])

    response = nav_typeahead(request)

    assert response.status_code == 200
    assert json.loads(response.content) == {
        "results": [],
        "has_more_events": False,
        "pagination": {"more": False},
    }


def test_nav_typeahead_short_query_non_admin_invalid_page(monkeypatch):
    rf = RequestFactory()
    request = rf.get("/orga/nav/typeahead/", {"query": "zz", "page": "not-an-int"})
    request.user = _make_user(
        email="other@example.com",
        name="Other",
        is_administrator=False,
        events=[],
    )
    monkeypatch.setattr(
        typeahead_views.Organiser, "objects", _DummyManager(_DummyQuerySet([]))
    )
    monkeypatch.setattr(
        typeahead_views.Submission, "objects", _DummyManager(_DummyQuerySet([]))
    )
    monkeypatch.setattr(
        typeahead_views.SpeakerProfile, "objects", _DummyManager(_DummyQuerySet([]))
    )
    monkeypatch.setattr(
        typeahead_views.User, "objects", _DummyManager(_DummyQuerySet([]))
    )

    response = nav_typeahead(request)

    assert response.status_code == 200
    assert json.loads(response.content) == {
        "results": [],
        "pagination": {"more": False},
    }


def test_nav_typeahead_long_query_admin_with_matching_user_and_organiser_in_results(
    monkeypatch,
):
    rf = RequestFactory()
    orga = SimpleNamespace(pk=10)
    event = SimpleNamespace(pk=20)
    submission = SimpleNamespace(pk=30)
    admin_user = SimpleNamespace(pk=40)
    speaker = SimpleNamespace(pk=50)

    request = rf.get(
        "/orga/nav/typeahead/", {"query": "ada", "organiser": "10", "page": "1"}
    )
    request.user = _make_user(
        email="ada@example.com",
        name="Ada",
        is_administrator=True,
        events=[event],
        submission_events=[event],
    )

    monkeypatch.setattr(
        typeahead_views.Organiser, "objects", _DummyManager(_DummyQuerySet([orga]))
    )
    monkeypatch.setattr(
        typeahead_views.Submission,
        "objects",
        _DummyManager(_DummyQuerySet([submission])),
    )
    monkeypatch.setattr(
        typeahead_views.SpeakerProfile,
        "objects",
        _DummyManager(_DummyQuerySet([speaker])),
    )
    monkeypatch.setattr(
        typeahead_views.User,
        "objects",
        _DummyManager(_DummyQuerySet([admin_user], total=25)),
    )
    monkeypatch.setattr(
        typeahead_views, "speaker_access_events_for_user", lambda *, user: [event]
    )
    monkeypatch.setattr(
        typeahead_views, "serialize_user", lambda u: {"type": "user", "exact": True}
    )
    monkeypatch.setattr(
        typeahead_views,
        "serialize_orga",
        lambda o, q: {"type": "orga", "id": o.pk, "exact": False},
    )
    monkeypatch.setattr(
        typeahead_views,
        "serialize_event",
        lambda e, q: {"type": "event", "id": e.pk, "exact": False},
    )
    monkeypatch.setattr(
        typeahead_views,
        "serialize_submission",
        lambda s, q: {"type": "sub", "id": s.pk, "exact": True},
    )
    monkeypatch.setattr(
        typeahead_views,
        "serialize_admin_user",
        lambda u, q: {"type": "admin_user", "id": u.pk, "exact": False},
    )
    monkeypatch.setattr(
        typeahead_views,
        "serialize_speaker",
        lambda sp, q: {"type": "speaker", "id": sp.pk, "exact": False},
    )

    response = nav_typeahead(request)
    data = json.loads(response.content)

    assert response.status_code == 200
    assert data["pagination"] == {"more": True}
    assert all("exact" not in item for item in data["results"])
    assert [item["type"] for item in data["results"]].count("orga") == 1
    assert data["results"][0]["type"] == "user"
    assert data["results"][1]["type"] == "sub"


def test_nav_typeahead_long_query_no_submission_events_and_organiser_not_in_results(
    monkeypatch,
):
    rf = RequestFactory()
    orga = SimpleNamespace(pk=10)
    request = rf.get(
        "/orga/nav/typeahead/", {"query": "ada", "organiser": "10", "page": "2"}
    )
    request.user = _make_user(
        email="ada@example.com",
        name="Ada",
        is_administrator=False,
        events=[],
        submission_events=[],
    )

    # qs_orga has [orga] at index 0 for .first(), so offset=20 yields [] on slice
    monkeypatch.setattr(
        typeahead_views.Organiser, "objects", _DummyManager(_DummyQuerySet([orga]))
    )
    monkeypatch.setattr(
        typeahead_views.Submission, "objects", _DummyManager(_DummyQuerySet([]))
    )
    monkeypatch.setattr(
        typeahead_views.SpeakerProfile, "objects", _DummyManager(_DummyQuerySet([]))
    )
    monkeypatch.setattr(
        typeahead_views.User, "objects", _DummyManager(_DummyQuerySet([]))
    )
    monkeypatch.setattr(
        typeahead_views, "speaker_access_events_for_user", lambda *, user: []
    )
    monkeypatch.setattr(
        typeahead_views, "serialize_user", lambda u: {"type": "user", "exact": False}
    )
    monkeypatch.setattr(
        typeahead_views,
        "serialize_orga",
        lambda o, q: {"type": "orga", "id": o.pk, "exact": False},
    )

    response = nav_typeahead(request)
    data = json.loads(response.content)

    assert response.status_code == 200
    assert data["results"] == [{"type": "user"}, {"type": "orga", "id": 10}]
    assert data["pagination"] == {"more": False}
