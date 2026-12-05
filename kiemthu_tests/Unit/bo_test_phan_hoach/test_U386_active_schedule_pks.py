# U386 (active_schedule_pks) — Bộ test Phân hoạch
import pytest
from pretalx.schedule.domain.room import active_schedule_pks
from tests.factories import EventFactory, ScheduleFactory


@pytest.mark.django_db
def test_U386_BB_01():
    event = EventFactory()
    assert active_schedule_pks(event) == [event.wip_schedule.pk]


@pytest.mark.django_db
def test_U386_BB_02():
    event = EventFactory()
    released = ScheduleFactory(event=event, version="v1")
    assert active_schedule_pks(event) == [event.wip_schedule.pk, released.pk]
