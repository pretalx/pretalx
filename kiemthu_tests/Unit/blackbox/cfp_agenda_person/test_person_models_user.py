import pytest
from django.core.exceptions import ValidationError

from pretalx.person.models.user import validate_username
from tests.factories import EventFactory, OrganiserFactory, TeamFactory, TrackFactory, UserFactory

MARKUP_MSG = "Your username must not contain HTML or other markup."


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


@pytest.mark.django_db
@pytest.mark.parametrize(
    "name, expected",
    [("émile", "É"), ("", "UU"), ("alice", "A"), ("alice bob", "AB"), ("alice bob carol", "AB")],
    ids=["U385-BB-01", "U385-BB-02", "U385-BB-03", "U385-BB-04", "U385-BB-05"],
)
def test_get_initials(name, expected):
    user = UserFactory.build(name=name)
    assert user.get_initials() == expected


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


@pytest.mark.django_db
def test_U080_BB_01(django_assert_num_queries):
    event = EventFactory()
    user = UserFactory()
    user.event_permission_cache = {event.pk: {"permissions": {"x"}}}
    with django_assert_num_queries(0):
        assert user.get_permissions_for_event(event) == {"x"}


@pytest.mark.django_db
def test_U080_BB_02():
    event = EventFactory()
    user = UserFactory(is_administrator=True)
    _team(user, OrganiserFactory(), all_events=True, is_reviewer=True)
    assert user.get_permissions_for_event(event) == {
        "can_create_events",
        "can_change_teams",
        "can_change_organiser_settings",
        "can_change_event_settings",
        "can_change_submissions",
    }
    assert user.event_permission_cache[event.pk]["reviewer_team_pks"] == set()


@pytest.mark.django_db
def test_U080_BB_03():
    event = EventFactory()
    user = UserFactory()
    _team(user, event.organiser, all_events=True, is_reviewer=True)
    assert user.get_permissions_for_event(event) == {"is_reviewer"}
    assert user.event_permission_cache[event.pk]["reviewer_team_pks"] == {"__all__"}


@pytest.mark.django_db
def test_U080_BB_04():
    event = EventFactory()
    user = UserFactory()
    t1 = TrackFactory(event=event)
    team = _team(user, event.organiser, limit_events=[event], is_reviewer=True, limit_tracks=[t1])
    assert user.get_permissions_for_event(event) == {"is_reviewer"}
    assert user.event_permission_cache[event.pk]["reviewer_team_pks"] == {team.pk}


@pytest.mark.django_db
def test_U080_BB_05():
    event = EventFactory()
    user = UserFactory()
    assert user.get_permissions_for_event(event) == set()
    assert user.event_permission_cache[event.pk] == {
        "permissions": set(),
        "reviewer_team_pks": set(),
    }


@pytest.mark.django_db
def test_U080_BB_06():
    event = EventFactory()
    user = UserFactory()
    _team(user, event.organiser, all_events=True, can_change_submissions=True)
    assert user.get_permissions_for_event(event) == {"can_change_submissions"}
    assert user.event_permission_cache[event.pk]["reviewer_team_pks"] == set()


@pytest.mark.django_db
def test_U080_BB_07():
    event = EventFactory()
    user = UserFactory()
    track = TrackFactory(event=event)
    _team(user, event.organiser, all_events=True, is_reviewer=True)
    _team(user, event.organiser, all_events=True, is_reviewer=True, limit_tracks=[track])
    user.get_permissions_for_event(event)
    assert user.event_permission_cache[event.pk]["reviewer_team_pks"] == {"__all__"}
