# U177 (validate_slot_within_event) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from pretalx.schedule.validators.slot import validate_slot_within_event


pytestmark = pytest.mark.unit

def _dt(hour):
    return dt.datetime(2025, 5, 1, hour, 0, tzinfo=dt.timezone.utc)


@pytest.mark.parametrize(
    ("value", "event"),
    (
        (None, SimpleNamespace(datetime_from=_dt(9), datetime_to=_dt(18))),
        (_dt(10), None),
        (_dt(10), SimpleNamespace(datetime_from=None, datetime_to=None)),
        (_dt(10), SimpleNamespace(datetime_from=_dt(9), datetime_to=_dt(18))),
    ),
)
def test_validate_slot_within_event_allows_valid_or_missing_bounds(value, event):
    validate_slot_within_event(value, event=event)


def test_validate_slot_within_event_rejects_before_start():
    event = SimpleNamespace(datetime_from=_dt(9), datetime_to=_dt(18))
    with pytest.raises(ValidationError):
        validate_slot_within_event(_dt(8), event=event)


def test_validate_slot_within_event_rejects_after_end():
    event = SimpleNamespace(datetime_from=_dt(9), datetime_to=_dt(18))
    with pytest.raises(ValidationError):
        validate_slot_within_event(_dt(19), event=event)
