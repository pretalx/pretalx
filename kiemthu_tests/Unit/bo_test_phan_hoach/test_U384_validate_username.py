# U384 (validate_username) — Bộ test Phân hoạch
import pytest
from django.core.exceptions import ValidationError
from pretalx.person.models.user import validate_username
from tests.factories import EventFactory, OrganiserFactory, TeamFactory, TrackFactory, UserFactory


MARKUP_MSG = "Your username must not contain HTML or other markup."

def _team(user, organiser, **kwargs):
    events = kwargs.pop("limit_events", None)
    tracks = kwargs.pop("limit_tracks", None)
    kwargs.setdefault("can_change_submissions", False)
    team = TeamFactory(organiser=organiser, **kwargs)
    team.members.add(user)
    if events:
        team.limit_events.add(*events)
    if tracks:
        team.limit_tracks.add(*tracks)
    return team


@pytest.mark.parametrize(
    "value", ["Jane Doe", "a < b"], ids=["U384-BB-01", "U384-BB-02"]
)
def test_validate_username_ok(value):
    validate_username(value)


@pytest.mark.parametrize(
    "value",
    [
        pytest.param("**Jane**", id="U384-BB-03"),
        pytest.param(
            "<b>Jane</b>",
            id="U384-BB-04",
            marks=pytest.mark.xfail(
                reason="NGHI LỖI: render_markdown giữ nguyên thẻ <b> (được phép) nên "
                "validate_username không chặn HTML như thông điệp mô tả",
                strict=True,
            ),
        ),
        pytest.param("Jane\n\nDoe", id="U384-BB-05"),
    ],
)
def test_validate_username_markup(value):
    with pytest.raises(ValidationError, match=MARKUP_MSG):
        validate_username(value)
