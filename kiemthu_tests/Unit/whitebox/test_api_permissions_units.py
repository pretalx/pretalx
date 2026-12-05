from types import SimpleNamespace

import pytest

from pretalx.api import permissions as api_permissions

pytestmark = pytest.mark.unit


def _make_token(
    *,
    all_events=True,
    limit_events=(),
    endpoint_allowed=True,
):
    return SimpleNamespace(
        all_events=all_events,
        limit_events=SimpleNamespace(all=lambda: list(limit_events)),
        has_endpoint_permission=lambda endpoint, action: endpoint_allowed,
    )


def _make_view(
    *,
    action="list",
    detail=False,
    endpoint="submissions",
    permission_map=None,
    model_perm="event.view_submission",
):
    model = SimpleNamespace(get_perm=lambda model_action: f"model:{model_action}")
    return SimpleNamespace(
        action=action,
        detail=detail,
        endpoint=endpoint,
        permission_map=permission_map,
        queryset=SimpleNamespace(model=model),
    )


def _make_request(
    *,
    auth=None,
    event=None,
    organiser=None,
    has_perm_result=True,
    perm_calls=None,
):
    def has_perm(perm, obj):
        if perm_calls is not None:
            perm_calls.append((perm, obj))
        return has_perm_result

    req = SimpleNamespace(
        auth=auth,
        user=SimpleNamespace(has_perm=has_perm, is_anonymous=True),
    )
    if event is not None:
        req.event = event
    if organiser is not None:
        req.organiser = organiser
    return req


def test_has_permission_without_token_uses_permission_map_and_log_action():
    perm_calls = []
    event = SimpleNamespace(slug="e1")
    request = _make_request(auth=None, event=event, perm_calls=perm_calls)
    view = _make_view(
        action="log",
        detail=False,
        permission_map={"retrieve": "custom.view_log"},
    )

    assert api_permissions.ApiPermission()._has_permission(view, None, request) is True
    assert perm_calls == [("custom.view_log", event)]


def test_has_permission_without_permission_map_uses_model_perm():
    perm_calls = []
    organiser = SimpleNamespace(slug="org")
    obj = SimpleNamespace(pk=42)
    request = _make_request(
        auth=None,
        organiser=organiser,
        has_perm_result=False,
        perm_calls=perm_calls,
    )
    view = _make_view(action="retrieve", detail=True, permission_map=None)

    assert api_permissions.ApiPermission()._has_permission(view, obj, request) is False
    assert perm_calls == [("model:view", obj)]


def test_has_permission_detail_without_obj_returns_true_early():
    request = _make_request(auth=None, event=SimpleNamespace())
    view = _make_view(action="retrieve", detail=True)

    assert api_permissions.ApiPermission()._has_permission(view, None, request) is True


def test_has_permission_token_event_not_in_limit_events_returns_false():
    event = SimpleNamespace(slug="e1")
    token = _make_token(all_events=False, limit_events=[])
    request = _make_request(auth=token, event=event)
    view = _make_view()

    assert api_permissions.ApiPermission()._has_permission(view, None, request) is False


@pytest.mark.parametrize(
    ("only_reviewer", "can_view_names", "expected"),
    (
        (True, False, False),
        (True, True, True),
        (False, False, True),
    ),
)
def test_has_permission_token_event_reviewer_anonymisation_check(
    monkeypatch, only_reviewer, can_view_names, expected
):
    event = SimpleNamespace(slug="e1")
    token = _make_token(all_events=False, limit_events=[event])
    request = _make_request(auth=token, event=event)
    view = _make_view(endpoint=None, permission_map={"list": "perm.list"})

    monkeypatch.setattr(api_permissions, "is_only_reviewer", lambda u, e: only_reviewer)
    monkeypatch.setattr(
        api_permissions, "can_view_speaker_names", lambda u, e: can_view_names
    )

    assert (
        api_permissions.ApiPermission()._has_permission(view, None, request)
        is expected
    )


@pytest.mark.parametrize(
    ("coverage", "expected"),
    (
        ({"total": 0, "uncovered": 0}, False),
        ({"total": 2, "uncovered": 1}, False),
        ({"total": 2, "uncovered": 0}, True),
    ),
)
def test_has_permission_token_organiser_event_coverage(coverage, expected):
    organiser = SimpleNamespace(
        events=SimpleNamespace(aggregate=lambda **kwargs: coverage)
    )
    token = _make_token(all_events=False, limit_events=[])
    request = _make_request(auth=token, organiser=organiser)
    view = _make_view(endpoint=None, permission_map={"list": "perm.list"})

    assert (
        api_permissions.ApiPermission()._has_permission(view, None, request)
        is expected
    )


def test_has_permission_token_without_event_or_organiser_skips_scope_checks():
    token = _make_token(all_events=False, endpoint_allowed=True)
    request = _make_request(auth=token)
    request.organiser = None
    view = _make_view(detail=True, endpoint="submissions")

    assert api_permissions.ApiPermission()._has_permission(view, None, request) is True


def test_has_permission_token_endpoint_denied_returns_false():
    event = SimpleNamespace(slug="e1")
    token = _make_token(all_events=True, endpoint_allowed=False)
    request = _make_request(auth=token, event=event)
    view = _make_view(action="log", endpoint="submissions")

    assert api_permissions.ApiPermission()._has_permission(view, None, request) is False
