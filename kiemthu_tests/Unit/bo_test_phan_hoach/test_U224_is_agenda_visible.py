# U224 (is_agenda_visible) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.contrib.auth.models import AnonymousUser
from pretalx.agenda.rules import event_uses_feedback, is_agenda_visible
from pretalx.schedule.domain.release import freeze_schedule
from tests.factories import EventFactory, SubmissionFactory


@pytest.mark.django_db
def test_U224_BB_01():
    event = EventFactory(is_public=True)
    event.feature_flags["show_schedule"] = True
    event.save()
    freeze_schedule(event.wip_schedule, name="v1")
    result = is_agenda_visible(AnonymousUser(), event)
    assert result is True


def test_U224_BB_02():
    obj = SimpleNamespace(event=None)
    assert is_agenda_visible(AnonymousUser(), obj) is False


@pytest.mark.django_db
def test_U224_BB_03():
    event = EventFactory(is_public=False)
    event.feature_flags["show_schedule"] = True
    event.save()
    freeze_schedule(event.wip_schedule, name="v1")
    assert is_agenda_visible(AnonymousUser(), event) is False


@pytest.mark.django_db
def test_U224_BB_04():
    event = EventFactory(is_public=True)
    event.feature_flags["show_schedule"] = False
    event.save()
    freeze_schedule(event.wip_schedule, name="v1")
    assert is_agenda_visible(AnonymousUser(), event) is False


@pytest.mark.django_db
def test_U224_BB_05():
    event = EventFactory(is_public=True)
    event.feature_flags["show_schedule"] = True
    event.save()
    assert is_agenda_visible(AnonymousUser(), event) is False
