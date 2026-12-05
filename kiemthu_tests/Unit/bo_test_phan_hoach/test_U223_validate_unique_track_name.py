# U223 (validate_unique_track_name) — Bộ test Phân hoạch
import pytest
from django.core.exceptions import ValidationError
from pretalx.submission.models import Track
from pretalx.submission.validators.track import validate_unique_track_name
from tests.factories import EventFactory, TrackFactory
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


@pytest.mark.django_db
def test_U223_BB_01():
    event = EventFactory()
    TrackFactory(event=event, name="Web")
    validate_unique_track_name(Track(event=event, name="AI"))


@pytest.mark.django_db
def test_U223_BB_02():
    track = TrackFactory(name="AI")
    track.name = "AI"
    validate_unique_track_name(track)


def test_U223_BB_03():
    validate_unique_track_name(Track(name="AI"))


@pytest.mark.django_db
def test_U223_BB_04():
    event = EventFactory()
    TrackFactory(event=event, name="AI")
    with pytest.raises(ValidationError) as exc:
        validate_unique_track_name(Track(event=event, name="AI"))
    assert exc.value.message_dict == {"name": ["You already have a track by this name!"]}
