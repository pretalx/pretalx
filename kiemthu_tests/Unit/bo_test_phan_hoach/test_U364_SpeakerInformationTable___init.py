# U364 (SpeakerInformationTable.__init__) — Bộ test Phân hoạch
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
def test_U364_BB_01(event, orga_user):
    other = EventFactory(organiser=event.organiser)
    other.feature_flags["use_tracks"] = False
    SpeakerInformationTable([], event=other, user=orga_user)
    event.feature_flags["use_tracks"] = True
    event.save()
    TrackFactory(event=event)
    table = SpeakerInformationTable([], event=event, user=orga_user)
    assert "limit_tracks" not in table.exclude
    assert "limit_tracks" not in (SpeakerInformationTable._meta.exclude or ())


@pytest.mark.django_db
def test_U364_BB_02(event, orga_user):
    event.feature_flags["use_tracks"] = False
    table = SpeakerInformationTable([], event=event, user=orga_user)
    assert "limit_tracks" in table.exclude
