# U223 (validate_unique_track_name) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from pretalx.submission.validators.track import validate_unique_track_name


pytestmark = pytest.mark.unit

class _DummyTracksQuery:
    def __init__(self, siblings):
        self._siblings = siblings
        self.excluded_pk = None

    def exclude(self, *, pk):
        self.excluded_pk = pk
        return self._siblings


def test_validate_unique_track_name_skips_without_event_or_name():
    validate_unique_track_name(SimpleNamespace(event_id=None, name="Security"))
    validate_unique_track_name(SimpleNamespace(event_id=1, name=""))


def test_validate_unique_track_name_allows_distinct_sibling_names():
    siblings = _DummyTracksQuery([SimpleNamespace(name="Frontend")])
    track = SimpleNamespace(
        pk=5,
        event_id=1,
        name="Backend",
        event=SimpleNamespace(tracks=siblings),
    )

    validate_unique_track_name(track)

    assert siblings.excluded_pk == 5


def test_validate_unique_track_name_rejects_duplicate_name():
    siblings = _DummyTracksQuery([SimpleNamespace(name="Security")])
    track = SimpleNamespace(
        pk=5,
        event_id=1,
        name="Security",
        event=SimpleNamespace(tracks=siblings),
    )

    with pytest.raises(ValidationError) as exc_info:
        validate_unique_track_name(track)

    assert "name" in exc_info.value.message_dict
