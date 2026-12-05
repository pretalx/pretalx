# U225 (ScheduleMixin.get_object) — Bộ test Phân hoạch
import pytest
from django.http import HttpResponse
from pretalx.agenda.views.schedule import ScheduleMixin, ScheduleView
from pretalx.schedule.domain.release import freeze_schedule
from tests.factories import EventFactory
from tests.utils import make_request, make_view


@pytest.mark.django_db
def test_U225_BB_01():
    event = EventFactory()
    freeze_schedule(event.wip_schedule, name="v2")
    request = make_request(event)
    view = make_view(ScheduleMixin, request)
    schedule = view.get_object()
    assert schedule.version == "v2"
    assert schedule.event is event


@pytest.mark.django_db
def test_U225_BB_02():
    event = EventFactory()
    freeze_schedule(event.wip_schedule, name="v1")
    freeze_schedule(event.wip_schedule, name="v2")
    request = make_request(event)
    view = make_view(ScheduleMixin, request, version="V1")
    schedule = view.get_object()
    assert schedule.version == "v1"
    assert schedule.event is event


@pytest.mark.django_db
def test_U225_BB_03():
    event = EventFactory()
    request = make_request(event)
    view = make_view(ScheduleMixin, request, version="nope")
    assert view.get_object() is None
