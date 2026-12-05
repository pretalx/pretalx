# U080 (User.get_permissions_for_event) — Bộ test Biên & Cận biên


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
