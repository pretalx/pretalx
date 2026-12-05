from types import SimpleNamespace

import pytest
from django.core.exceptions import ValidationError

from pretalx.person.models.user import User, validate_username

pytestmark = pytest.mark.unit


@pytest.mark.parametrize("username", ("Alice <Bob>", "plain_user"))
def test_validate_username_accepts_plain_text_and_single_angle_brackets(username):
    validate_username(username)


def test_validate_username_rejects_html_or_markdown():
    with pytest.raises(ValidationError, match="must not contain HTML"):
        validate_username("**Admin**")


@pytest.mark.parametrize(
    ("name", "expected"),
    (
        ("Ada Lovelace", "AL"),
        ("Ada Byron Lovelace", "AB"),
        ("Cher", "C"),
        (None, "UU"),
    ),
)
def test_user_get_initials(name, expected):
    user = User.__new__(User)
    user.name = name

    assert user.get_initials() == expected


def _make_user(*, is_admin=False, teams=None, event_permission_cache=None):
    user = User.__new__(User)
    user.is_administrator = is_admin
    user.__dict__["cached_teams"] = list(teams or [])
    user.__dict__["event_permission_cache"] = (
        dict(event_permission_cache) if event_permission_cache is not None else {}
    )
    return user


def _make_team(
    *,
    pk,
    organiser_id,
    permission_set,
    all_events=False,
    limit_event_pks=(),
    is_reviewer=False,
    limit_track_pks=(),
):
    return SimpleNamespace(
        pk=pk,
        organiser_id=organiser_id,
        permission_set=set(permission_set),
        all_events=all_events,
        limit_event_pks=set(limit_event_pks),
        is_reviewer=is_reviewer,
        limit_track_pks=set(limit_track_pks),
    )


def test_get_permissions_for_event_returns_cached_permissions():
    event = SimpleNamespace(pk=1, organiser_id=10)
    user = _make_user(
        event_permission_cache={1: {"permissions": {"cached_perm"}}},
    )

    assert user.get_permissions_for_event(event) == {"cached_perm"}


def test_get_permissions_for_event_administrator_with_no_teams():
    event = SimpleNamespace(pk=2, organiser_id=10)
    user = _make_user(
        is_admin=True,
        event_permission_cache={2: {"other": "value"}},
    )

    perms = user.get_permissions_for_event(event)

    assert perms == {
        "can_create_events",
        "can_change_teams",
        "can_change_organiser_settings",
        "can_change_event_settings",
        "can_change_submissions",
    }
    assert user.event_permission_cache[2] == {
        "permissions": perms,
        "reviewer_team_pks": set(),
    }


def test_get_permissions_for_event_combines_matching_teams_and_track_restrictions():
    event = SimpleNamespace(pk=5, organiser_id=10)
    teams = [
        _make_team(
            pk=1,
            organiser_id=99,
            permission_set={"wrong_org"},
            all_events=True,
        ),
        _make_team(
            pk=2,
            organiser_id=10,
            permission_set={"wrong_event"},
            all_events=False,
            limit_event_pks={6},
        ),
        _make_team(
            pk=3,
            organiser_id=10,
            permission_set={"can_change_submissions"},
            all_events=True,
            is_reviewer=False,
        ),
        _make_team(
            pk=4,
            organiser_id=10,
            permission_set={"is_reviewer"},
            all_events=False,
            limit_event_pks={5},
            is_reviewer=True,
            limit_track_pks={101},
        ),
    ]
    user = _make_user(is_admin=False, teams=teams)

    perms = user.get_permissions_for_event(event)

    assert perms == {"can_change_submissions", "is_reviewer"}
    assert user.event_permission_cache[5]["reviewer_team_pks"] == {4}


def test_get_permissions_for_event_blanket_reviewer_team_short_circuits_track_pks():
    event = SimpleNamespace(pk=5, organiser_id=10)
    teams = [
        _make_team(
            pk=10,
            organiser_id=10,
            permission_set={"is_reviewer"},
            all_events=True,
            is_reviewer=True,
            limit_track_pks=set(),
        ),
        _make_team(
            pk=11,
            organiser_id=10,
            permission_set={"can_view_submissions"},
            all_events=True,
            is_reviewer=True,
            limit_track_pks={202},
        ),
    ]
    user = _make_user(is_admin=False, teams=teams)

    perms = user.get_permissions_for_event(event)

    assert perms == {"is_reviewer", "can_view_submissions"}
    assert user.event_permission_cache[5]["reviewer_team_pks"] == {"__all__"}
