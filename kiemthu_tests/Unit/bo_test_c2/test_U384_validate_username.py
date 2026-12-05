# U384 (validate_username) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from pretalx.person.models.user import User, validate_username


pytestmark = pytest.mark.unit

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


@pytest.mark.parametrize("username", ("Alice <Bob>", "plain_user"))
def test_validate_username_accepts_plain_text_and_single_angle_brackets(username):
    validate_username(username)


def test_validate_username_rejects_html_or_markdown():
    with pytest.raises(ValidationError, match="must not contain HTML"):
        validate_username("**Admin**")
