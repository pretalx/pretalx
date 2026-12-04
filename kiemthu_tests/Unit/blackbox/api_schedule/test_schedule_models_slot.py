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


# ---------- TalkSlot.clean (U176) ----------


@pytest.mark.django_db
@pytest.mark.parametrize(
    "start, end, with_room, hidden, errors",
    [
        (B(10, 10), B(10, 11), True, False, None),
        (None, None, False, False, None),
        (B(13, 10), None, False, False, {"start": [AFTER]}),
        (B(10, 10), B(10, 11), True, True, {"room": [str(ROOM_HIDDEN_ERROR)]}),
        (B(10, 0), B(10, 10), False, False, None),
        (B(10, 10), B(10, 10), False, False, None),
        (B(9, 23, 59, 59), B(10, 10), False, False, {"start": [BEFORE]}),
        (B(10, 0, 0, 1), B(10, 10), False, False, None),
        (B(12, 23), B(13, 0), False, False, {"end": [AFTER]}),
        (B(10, 10), B(10, 9, 59, 59), False, False, {"end": [ORDER]}),
        (B(10, 10), B(10, 10, 0, 1), False, False, None),
    ],
    ids=[f"U176-BB-{i:02d}" for i in range(1, 12)],
)
def test_talkslot_clean(start, end, with_room, hidden, errors):
    event = _event()
    room = RoomFactory(event=event, hidden=hidden) if with_room else None
    slot = TalkSlot(
        schedule=event.wip_schedule,
        submission=SubmissionFactory(event=event),
        room=room,
        start=start,
        end=end,
    )
    if errors is None:
        slot.clean()
    else:
        with pytest.raises(ValidationError) as exc:
            slot.clean()
        assert exc.value.message_dict == errors


# ---------- TalkSlot.event (U388) ----------


@pytest.mark.django_db
def test_U388_BB_01():
    event = _event()
    slot = TalkSlotFactory(submission=SubmissionFactory(event=event))
    assert slot.event == event


@pytest.mark.django_db
def test_U388_BB_02():
    event = _event()
    slot = TalkSlotFactory(schedule=event.wip_schedule, submission=None, room=None)
    assert slot.event == event


def test_U388_BB_03():
    slot = TalkSlot(submission=None)
    with pytest.raises(AttributeError):
        slot.event  # noqa: B018


# ---------- TalkSlot.signup_status (U303) ----------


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


# ---------- TalkSlot.frab_slug (U389) ----------


@pytest.mark.django_db
@pytest.mark.parametrize(
    "title, expected",
    [("Hello World!", "conf-42-hello-world"), ("日本語", "conf-42"), ("A", "conf-42-a")],
    ids=["U389-BB-01", "U389-BB-03", "U389-BB-04"],
)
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
