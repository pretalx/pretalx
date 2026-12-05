# U021 (ApiPermission._has_permission) — Bộ test Biên & Cận biên


from types import SimpleNamespace


from unittest.mock import MagicMock


import pytest


from pretalx.api.permissions import ApiPermission


from pretalx.event.models import Event


from pretalx.submission.models import Submission


from tests.factories import EventFactory, OrganiserFactory, SubmissionFactory


def _make_token(all_events=True, limit_events=None, allowed_endpoints=None):
    token = MagicMock()
    token.all_events = all_events
    token.limit_events.all.return_value = Event.objects.filter(
        pk__in=[e.pk for e in (limit_events or [])]
    )
    allowed = allowed_endpoints or {}
    token.has_endpoint_permission.side_effect = lambda ep, act: act in allowed.get(ep, set())
    return token


def _make_view(action="list", detail=False, endpoint=None, permission_map=None):
    view = SimpleNamespace(
        action=action,
        detail=detail,
        queryset=SimpleNamespace(model=Submission),
    )
    if endpoint is not None:
        view.endpoint = endpoint
    if permission_map is not None:
        view.permission_map = permission_map
    return view


@pytest.mark.django_db
def test_U021_BB_10():
    org = OrganiserFactory()
    token = _make_token(all_events=False, limit_events=[])
    user = MagicMock()
    req = SimpleNamespace(event=None, organiser=org, auth=token, user=user)
    view = _make_view(action="list", detail=False, endpoint="organisers")
    assert ApiPermission()._has_permission(view, None, req) is False


@pytest.mark.django_db
def test_U021_BB_11():
    org = OrganiserFactory()
    e1 = EventFactory(organiser=org)
    token = _make_token(
        all_events=False,
        limit_events=[e1],
        allowed_endpoints={"organisers": {"list"}},
    )
    user = MagicMock()
    user.has_perm.return_value = True
    req = SimpleNamespace(event=None, organiser=org, auth=token, user=user)
    view = _make_view(action="list", detail=False, endpoint="organisers")
    assert ApiPermission()._has_permission(view, None, req) is True


@pytest.mark.django_db
def test_U021_BB_12():
    org = OrganiserFactory()
    e1 = EventFactory(organiser=org)
    EventFactory(organiser=org)
    token = _make_token(all_events=False, limit_events=[e1])
    user = MagicMock()
    req = SimpleNamespace(event=None, organiser=org, auth=token, user=user)
    view = _make_view(action="list", detail=False, endpoint="organisers")
    assert ApiPermission()._has_permission(view, None, req) is False
