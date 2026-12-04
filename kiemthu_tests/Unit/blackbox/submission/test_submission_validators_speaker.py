from types import SimpleNamespace

import pytest
from django.core.exceptions import ValidationError

from pretalx.submission.validators.speaker import validate_speakers_within_limit


def _event(max_speakers):
    return SimpleNamespace(cfp=SimpleNamespace(max_speakers=max_speakers))


@pytest.mark.parametrize(
    "max_speakers, current, pending, additional",
    [(3, 1, 0, 1), (None, 1, 0, 10), (3, 1, 1, 1), (None, 1, 0, 49), (3, 1, 0, 1)],
    ids=["U310-BB-01", "U310-BB-02", "U310-BB-05", "U310-BB-06", "U310-BB-07"],
)
def test_within_limit_ok(max_speakers, current, pending, additional):
    validate_speakers_within_limit(
        _event(max_speakers), current=current, pending=pending, additional=additional
    )


@pytest.mark.parametrize(
    "max_speakers, current, pending, additional, message",
    [
        (3, 3, 1, 1, "This would exceed the maximum of 3 speakers per proposal. Currently: 3 speaker(s) and 1 pending invitation(s)."),
        (3, 2, 1, 1, "This would exceed the maximum of 3 speakers per proposal. Currently: 2 speaker(s) and 1 pending invitation(s)."),
        (None, 1, 0, 50, "maximum of 50 speakers"),
    ],
    ids=["U310-BB-03", "U310-BB-08", "U310-BB-09"],
)
def test_within_limit_error(max_speakers, current, pending, additional, message):
    with pytest.raises(ValidationError) as exc:
        validate_speakers_within_limit(
            _event(max_speakers), current=current, pending=pending, additional=additional
        )
    assert message in exc.value.messages[0]


@pytest.mark.xfail(
    reason="NGHI LỖI: chặn cả khi additional=0 nếu đã vượt giới hạn", strict=True
)
def test_U310_BB_04():
    validate_speakers_within_limit(_event(1), current=2, pending=0, additional=0)
