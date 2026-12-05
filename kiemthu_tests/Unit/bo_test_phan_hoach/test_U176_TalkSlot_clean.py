# U176 (TalkSlot.clean) — Bộ test Phân hoạch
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
@pytest.mark.parametrize('start, end, with_room, hidden, errors', [(B(10, 10), B(10, 11), True, False, None), (None, None, False, False, None), (B(13, 10), None, False, False, {'start': [AFTER]}), (B(10, 10), B(10, 11), True, True, {'room': [str(ROOM_HIDDEN_ERROR)]})], ids=['U176-BB-01', 'U176-BB-02', 'U176-BB-03', 'U176-BB-04'])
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
