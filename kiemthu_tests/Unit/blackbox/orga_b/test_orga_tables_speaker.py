from types import SimpleNamespace

import pytest

from pretalx.orga.tables.speaker import SpeakerInformationTable, SpeakerTable
from tests.factories import EventFactory, SpeakerFactory, TrackFactory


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


@pytest.mark.django_db
@pytest.mark.parametrize(
    "count, arrived, expected",
    [(3, True, True), (3, False, False), (None, True, None),
     (1, True, True), (0, True, None), (2, False, False)],
    ids=[f"U365-BB-0{i}" for i in range(1, 7)],
)
def test_value_has_arrived(event, orga_user, count, arrived, expected):
    table = SpeakerTable([], event=event, user=orga_user)
    record = SimpleNamespace(accepted_submission_count=count, has_arrived=arrived)
    assert table.value_has_arrived(record) is expected


@pytest.mark.django_db
@pytest.mark.parametrize(
    "managed, expected",
    [(True, "Managed"), (False, "Self-managed")],
    ids=["U366-BB-01", "U366-BB-02"],
)
def test_render_speaker_type(event, orga_user, managed, expected):
    profile = SpeakerFactory(event=event, **({"user": None} if managed else {}))
    table = SpeakerTable([], event=event, user=orga_user)
    assert str(table.render_speaker_type(profile)) == expected
