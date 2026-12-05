# U365 (SpeakerTable.value_has_arrived) — Bộ test Biên & Cận biên


from types import SimpleNamespace


import pytest


from pretalx.orga.tables.speaker import SpeakerInformationTable, SpeakerTable


from tests.factories import EventFactory, SpeakerFactory, TrackFactory


from tests.factories import EventFactory, TeamFactory, UserFactory


from tests.utils import make_orga_user


@pytest.fixture
def event():
    return EventFactory(name="Demo")


@pytest.fixture
def orga_user(event):
    return make_orga_user(event)


@pytest.fixture
def make_reviewer(event):
    """Tạo user thuộc một team reviewer của event."""

    def _make(tracks=(), user=None, **team_kwargs):
        team_kwargs.setdefault("can_change_submissions", False)
        team = TeamFactory(
            organiser=event.organiser, all_events=True, is_reviewer=True, **team_kwargs
        )
        user = user or UserFactory()
        team.members.add(user)
        if tracks:
            team.limit_tracks.set(tracks)
        return user

    return _make


@pytest.mark.django_db
@pytest.mark.parametrize('count, arrived, expected', [(1, True, True), (0, True, None), (2, False, False)], ids=['U365-BB-04', 'U365-BB-05', 'U365-BB-06'])
def test_value_has_arrived(event, orga_user, count, arrived, expected):
    table = SpeakerTable([], event=event, user=orga_user)
    record = SimpleNamespace(accepted_submission_count=count, has_arrived=arrived)
    assert table.value_has_arrived(record) is expected
