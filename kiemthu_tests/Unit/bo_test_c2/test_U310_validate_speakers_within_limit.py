# U310 (validate_speakers_within_limit) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from pretalx.submission.validators.speaker import (
    DEFAULT_MAX_SPEAKERS,
    validate_speakers_within_limit,
)


pytestmark = pytest.mark.unit

def _event(max_speakers):
    return SimpleNamespace(cfp=SimpleNamespace(max_speakers=max_speakers))


@pytest.mark.parametrize(
    ("max_speakers", "current", "pending", "additional"),
    (
        (3, 1, 1, 1),
        (None, DEFAULT_MAX_SPEAKERS - 1, 0, 1),
    ),
)
def test_validate_speakers_within_limit_allows_within_bound(
    max_speakers, current, pending, additional
):
    validate_speakers_within_limit(
        _event(max_speakers), current=current, pending=pending, additional=additional
    )


@pytest.mark.parametrize(
    ("max_speakers", "current", "pending", "additional"),
    (
        (3, 2, 1, 1),
        (None, DEFAULT_MAX_SPEAKERS, 0, 1),
    ),
)
def test_validate_speakers_within_limit_raises_when_exceeded(
    max_speakers, current, pending, additional
):
    with pytest.raises(ValidationError) as exc_info:
        validate_speakers_within_limit(
            _event(max_speakers), current=current, pending=pending, additional=additional
        )

    assert "maximum of" in str(exc_info.value)
