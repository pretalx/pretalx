# U174 (merged_speaker_availabilities) — Bộ test Biên
import datetime as dt
import pytest
from pretalx.schedule.domain.availability import merged_speaker_availabilities
from pretalx.schedule.models import Availability
from tests.factories import (
    EventFactory,
    RoomFactory,
    SpeakerFactory,
    SubmissionFactory,
    TalkSlotFactory,
)


def _dt(h, m=0):
    return dt.datetime(2026, 6, 10, h, m, tzinfo=dt.timezone.utc)


@pytest.mark.django_db
def test_U174_BB_04():
    event = EventFactory(date_from=dt.date(2026, 6, 10), date_to=dt.date(2026, 6, 12))
    sp = SpeakerFactory(event=event)
    sub = SubmissionFactory(event=event, state="confirmed")
    sub.speakers.add(sp)
    slot = TalkSlotFactory(schedule=event.wip_schedule, submission=sub)
    assert merged_speaker_availabilities(event.wip_schedule)[slot.id] == []
