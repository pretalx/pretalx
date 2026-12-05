# U256 (_build_datetime) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
from zoneinfo import ZoneInfo
import pytest
from django import forms
from pretalx.common.forms.validators import MaxDateTimeValidator, MinDateTimeValidator
from pretalx.submission.interfaces.forms import question as question_forms
from pretalx.submission.models.question import QuestionTarget


pytestmark = pytest.mark.unit

class _FakeUpload:
    def __init__(self, payload=None, error=None):
        self._payload = payload
        self._error = error

    def read(self):
        if self._error is not None:
            raise self._error
        return self._payload


@pytest.mark.parametrize(
    ("min_dt", "max_dt", "initial", "expected_validators"),
    (
        (
            dt.datetime(2026, 1, 1, 9, 0, tzinfo=dt.timezone.utc),
            dt.datetime(2026, 1, 2, 18, 0, tzinfo=dt.timezone.utc),
            "2026-01-01T12:00:00+00:00",
            (MinDateTimeValidator, MaxDateTimeValidator),
        ),
        (None, None, None, ()),
    ),
)
def test_build_datetime_sets_bounds_validators_and_initial(
    min_dt, max_dt, initial, expected_validators
):
    tz = ZoneInfo("Europe/Berlin")
    question = SimpleNamespace(
        min_datetime=min_dt,
        max_datetime=max_dt,
        event=SimpleNamespace(tz=tz),
    )

    field = question_forms._build_datetime(
        question=question, initial=initial, help_text="Pick a time"
    )

    if min_dt:
        assert field.widget.attrs["min"] == min_dt.isoformat()
    else:
        assert "min" not in field.widget.attrs
    if max_dt:
        assert field.widget.attrs["max"] == max_dt.isoformat()
    else:
        assert "max" not in field.widget.attrs
    if initial:
        assert field.initial == dt.datetime(2026, 1, 1, 13, 0, tzinfo=tz)
    else:
        assert field.initial is None
    assert tuple(type(v) for v in field.validators) == expected_validators
