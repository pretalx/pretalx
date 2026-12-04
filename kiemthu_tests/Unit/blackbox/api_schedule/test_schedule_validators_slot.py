import datetime as dt
from types import SimpleNamespace
from zoneinfo import ZoneInfo

import pytest
from django.core.exceptions import ValidationError

from pretalx.schedule.validators.slot import validate_slot_within_event

BERLIN = ZoneInfo("Europe/Berlin")
EVENT = SimpleNamespace(
    datetime_from=dt.datetime(2026, 6, 10, 0, 0, 0, tzinfo=BERLIN),
    datetime_to=dt.datetime(2026, 6, 12, 23, 59, 59, tzinfo=BERLIN),
)


@pytest.mark.parametrize(
    "value, event, expected_error",
    [
        (dt.datetime(2026, 6, 11, 12, 0, tzinfo=BERLIN), EVENT, None),
        (None, EVENT, None),
        (dt.datetime(2000, 1, 1, 0, 0, tzinfo=BERLIN), None, None),
        (dt.datetime(2026, 6, 10, 0, 0, 0, tzinfo=BERLIN), EVENT, None),
        (dt.datetime(2026, 6, 12, 23, 59, 59, tzinfo=BERLIN), EVENT, None),
        (
            dt.datetime(2026, 6, 9, 23, 59, 59, tzinfo=BERLIN),
            EVENT,
            "Scheduled times cannot be before the event starts.",
        ),
        (dt.datetime(2026, 6, 10, 0, 0, 1, tzinfo=BERLIN), EVENT, None),
        (dt.datetime(2026, 6, 12, 23, 59, 58, tzinfo=BERLIN), EVENT, None),
        (
            dt.datetime(2026, 6, 13, 0, 0, 0, tzinfo=BERLIN),
            EVENT,
            "Scheduled times cannot be after the event ends.",
        ),
    ],
    ids=[
        "U177-BB-01",
        "U177-BB-02",
        "U177-BB-03",
        "U177-BB-04",
        "U177-BB-05",
        "U177-BB-06",
        "U177-BB-07",
        "U177-BB-08",
        "U177-BB-09",
    ],
)
def test_validate_slot_within_event(value, event, expected_error):
    if expected_error:
        with pytest.raises(ValidationError, match=expected_error):
            validate_slot_within_event(value, event=event)
    else:
        validate_slot_within_event(value, event=event)
