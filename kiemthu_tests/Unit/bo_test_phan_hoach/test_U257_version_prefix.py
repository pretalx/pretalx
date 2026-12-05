# U257 (version_prefix) — Bộ test Phân hoạch
import json
import pytest
from django.http import Http404
from pretalx.agenda.views.widget import version_prefix, widget_data
from pretalx.schedule.domain.release import freeze_schedule
from tests.factories import EventFactory
from tests.utils import make_orga_user, make_request


def _release(event, name):
    wip = event.schedules.get(version__isnull=True)
    schedule, _ = freeze_schedule(wip, name=name, notify_speakers=False)
    for attr in ("wip_schedule", "current_schedule"):
        event.__dict__.pop(attr, None)
    return schedule


@pytest.mark.django_db
def test_U257_BB_01():
    event = EventFactory()
    _release(event, "v1")
    request = make_request(event)
    assert version_prefix(request, event, version=None) == "v1"


@pytest.mark.django_db
def test_U257_BB_02():
    event = EventFactory()
    request = make_request(event)
    assert version_prefix(request, event, version="v0") == "v0"
