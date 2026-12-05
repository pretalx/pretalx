# U176 (TalkSlot.clean) — Bộ test Biên & Cận biên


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
@pytest.mark.parametrize('start, end, with_room, hidden, errors', [(B(10, 0), B(10, 10), False, False, None), (B(10, 10), B(10, 10), False, False, None), (B(9, 23, 59, 59), B(10, 10), False, False, {'start': [BEFORE]}), (B(10, 0, 0, 1), B(10, 10), False, False, None), (B(12, 23), B(13, 0), False, False, {'end': [AFTER]}), (B(10, 10), B(10, 9, 59, 59), False, False, {'end': [ORDER]}), (B(10, 10), B(10, 10, 0, 1), False, False, None)], ids=['U176-BB-05', 'U176-BB-06', 'U176-BB-07', 'U176-BB-08', 'U176-BB-09', 'U176-BB-10', 'U176-BB-11'])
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
