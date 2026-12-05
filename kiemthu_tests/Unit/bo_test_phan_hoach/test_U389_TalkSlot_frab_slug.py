# U389 (TalkSlot.frab_slug) — Bộ test Phân hoạch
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
@pytest.mark.parametrize('title, expected', [('Hello World!', 'conf-42-hello-world')], ids=['U389-BB-01'])
def test_frab_slug(title, expected):
    event = _event(slug="conf")
    slot = TalkSlotFactory(submission=SubmissionFactory(event=event, pk=42, title=title))
    assert slot.frab_slug == expected


@pytest.mark.django_db
def test_U389_BB_02():
    event = _event(slug="conf", feature_flags={"present_multiple_times": True})
    sub = SubmissionFactory(event=event, pk=42, title="Ünïcödé Talk")
    TalkSlotFactory(submission=sub, start=B(10, 10), end=B(10, 11))
    later = TalkSlotFactory(submission=sub, start=B(11, 10), end=B(11, 11))
    assert later.frab_slug == "conf-42-1-unicode-talk"
