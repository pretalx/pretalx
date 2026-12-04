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
def test_U021_BB_01(mocker):
    event = EventFactory()
    token = _make_token(all_events=True)
    user = MagicMock()
    user.has_perm.return_value = True
    mocker.patch("pretalx.api.permissions.is_only_reviewer", return_value=False)
    req = SimpleNamespace(event=event, auth=token, user=user)
    view = _make_view(action="list", detail=False)
    assert ApiPermission()._has_permission(view, None, req) is True
    token.has_endpoint_permission.assert_not_called()
    user.has_perm.assert_called_once_with(Submission.get_perm("list"), event)


@pytest.mark.django_db
def test_U021_BB_02(mocker):
    event = EventFactory()
    sub = SubmissionFactory(event=event)
    token = _make_token(
        all_events=False,
        limit_events=[event],
        allowed_endpoints={"submissions": {"retrieve"}},
    )
    user = MagicMock()
    user.has_perm.return_value = True
    mocker.patch("pretalx.api.permissions.is_only_reviewer", return_value=True)
    mocker.patch("pretalx.api.permissions.can_view_speaker_names", return_value=True)
    req = SimpleNamespace(event=event, auth=token, user=user)
    view = _make_view(
        action="log",
        detail=True,
        endpoint="submissions",
        permission_map={"retrieve": "submission.view_submission"},
    )
    assert ApiPermission()._has_permission(view, sub, req) is True
    token.has_endpoint_permission.assert_called_once_with("submissions", "retrieve")
    user.has_perm.assert_called_once_with("submission.view_submission", sub)


@pytest.mark.django_db
def test_U021_BB_03():
    event = EventFactory()
    user = MagicMock()
    user.has_perm.return_value = True
    req = SimpleNamespace(event=event, auth=None, user=user)
    view = _make_view(action="create", detail=False, permission_map=None)
    assert ApiPermission()._has_permission(view, None, req) is True
    user.has_perm.assert_called_once_with(Submission.get_perm("create"), event)


@pytest.mark.django_db
def test_U021_BB_04():
    org = OrganiserFactory()
    e1 = EventFactory(organiser=org)
    e2 = EventFactory(organiser=org)
    token = _make_token(
        all_events=False,
        limit_events=[e1, e2],
        allowed_endpoints={"events": {"list"}},
    )
    user = MagicMock()
    user.has_perm.return_value = True
    req = SimpleNamespace(event=None, organiser=org, auth=token, user=user)
    view = _make_view(action="list", detail=False, endpoint="events")
    assert ApiPermission()._has_permission(view, None, req) is True
    user.has_perm.assert_called_once_with(Submission.get_perm("list"), org)


@pytest.mark.django_db
def test_U021_BB_05():
    event = EventFactory()
    other = EventFactory()
    token = _make_token(all_events=False, limit_events=[other])
    user = MagicMock()
    req = SimpleNamespace(event=event, auth=token, user=user)
    view = _make_view(action="list", detail=False, endpoint="submissions")
    assert ApiPermission()._has_permission(view, None, req) is False
    token.has_endpoint_permission.assert_not_called()
    user.has_perm.assert_not_called()


@pytest.mark.django_db
def test_U021_BB_06(mocker):
    event = EventFactory()
    token = _make_token(all_events=True)
    user = MagicMock()
    mocker.patch("pretalx.api.permissions.is_only_reviewer", return_value=True)
    mocker.patch("pretalx.api.permissions.can_view_speaker_names", return_value=False)
    req = SimpleNamespace(event=event, auth=token, user=user)
    view = _make_view(action="list", detail=False)
    assert ApiPermission()._has_permission(view, None, req) is False


@pytest.mark.django_db
def test_U021_BB_07(mocker):
    event = EventFactory()
    token = _make_token(all_events=True, allowed_endpoints={"submissions": {"list"}})
    user = MagicMock()
    mocker.patch("pretalx.api.permissions.is_only_reviewer", return_value=False)
    req = SimpleNamespace(event=event, auth=token, user=user)
    view = _make_view(action="destroy", detail=True, endpoint="submissions")
    assert ApiPermission()._has_permission(view, None, req) is False
    user.has_perm.assert_not_called()


@pytest.mark.django_db
def test_U021_BB_08(mocker):
    event = EventFactory()
    token = _make_token(all_events=True, allowed_endpoints={"submissions": {"retrieve"}})
    user = MagicMock()
    mocker.patch("pretalx.api.permissions.is_only_reviewer", return_value=False)
    req = SimpleNamespace(event=event, auth=token, user=user)
    view = _make_view(action="retrieve", detail=True, endpoint="submissions")
    assert ApiPermission()._has_permission(view, None, req) is True
    user.has_perm.assert_not_called()


@pytest.mark.django_db
def test_U021_BB_09():
    event = EventFactory()
    user = MagicMock()
    user.has_perm.return_value = False
    req = SimpleNamespace(event=event, auth=None, user=user)
    view = _make_view(action="list", detail=False)
    assert ApiPermission()._has_permission(view, None, req) is False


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
