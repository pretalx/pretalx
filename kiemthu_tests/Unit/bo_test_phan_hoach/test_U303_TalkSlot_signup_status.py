# U303 (TalkSlot.signup_status) — Bộ test Phân hoạch
import datetime as dt
from zoneinfo import ZoneInfo
import pytest
from django.core.exceptions import ValidationError
from pretalx.schedule.models import TalkSlot
from pretalx.schedule.models.slot import ROOM_HIDDEN_ERROR
from tests.factories import EventFactory, RoomFactory, SubmissionFactory, TalkSlotFactory


BERLIN = ZoneInfo("Europe/Berlin")

BEFORE = "Scheduled times cannot be before the event starts."

AFTER = "Scheduled times cannot be after the event ends."

ORDER = "The end time has to be after the start time."

def B(day, h, m=0, s=0):
    return dt.datetime(2026, 6, day, h, m, s, tzinfo=BERLIN)

def _event(**kwargs):
    return EventFactory(
        timezone="Europe/Berlin",
        date_from=dt.date(2026, 6, 10),
        date_to=dt.date(2026, 6, 12),
        **kwargs,
    )


@pytest.mark.django_db
def test_U303_BB_01(django_assert_num_queries):
    event = _event()
    slot = TalkSlotFactory(schedule=event.wip_schedule, submission=None, room=None)
    slot._annotated_signup_status = "full"
    with django_assert_num_queries(0):
        assert slot.signup_status == "full"


@pytest.mark.django_db
def test_U303_BB_02():
    slot = TalkSlotFactory(submission=SubmissionFactory(event=_event()))
    slot.submission.signup_status = "open"
    assert slot.signup_status == "open"
