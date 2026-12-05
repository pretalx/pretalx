# U310 (validate_speakers_within_limit) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from pretalx.submission.validators.speaker import validate_speakers_within_limit
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


def _event(max_speakers):
    return SimpleNamespace(cfp=SimpleNamespace(max_speakers=max_speakers))


@pytest.mark.parametrize('max_speakers, current, pending, additional', [(3, 1, 0, 1), (None, 1, 0, 10)], ids=['U310-BB-01', 'U310-BB-02'])
def test_within_limit_ok(max_speakers, current, pending, additional):
    validate_speakers_within_limit(
        _event(max_speakers), current=current, pending=pending, additional=additional
    )


@pytest.mark.parametrize('max_speakers, current, pending, additional, message', [(3, 3, 1, 1, 'This would exceed the maximum of 3 speakers per proposal. Currently: 3 speaker(s) and 1 pending invitation(s).')], ids=['U310-BB-03'])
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
