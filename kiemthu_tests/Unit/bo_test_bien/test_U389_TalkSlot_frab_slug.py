# U389 (TalkSlot.frab_slug) — Bộ test Biên & Cận biên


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
@pytest.mark.parametrize('title, expected', [('日本語', 'conf-42'), ('A', 'conf-42-a')], ids=['U389-BB-03', 'U389-BB-04'])
def test_frab_slug(title, expected):
    event = _event(slug="conf")
    slot = TalkSlotFactory(submission=SubmissionFactory(event=event, pk=42, title=title))
    assert slot.frab_slug == expected
