# U385 (User.get_initials) — Bộ test Phân hoạch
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
@pytest.mark.parametrize('name, expected', [('émile', 'É'), ('', 'UU')], ids=['U385-BB-01', 'U385-BB-02'])
def test_get_initials(name, expected):
    user = UserFactory.build(name=name)
    assert user.get_initials() == expected
