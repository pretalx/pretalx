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


@pytest.mark.django_db
def test_U311_BB_01():
    event = EventFactory()
    event.feature_flags["use_feedback"] = True
    event.save()
    assert event_uses_feedback(AnonymousUser(), event) is True


@pytest.mark.django_db
def test_U311_BB_02():
    sub = SubmissionFactory()
    sub.event.feature_flags["use_feedback"] = False
    sub.event.save()
    assert event_uses_feedback(AnonymousUser(), sub) is False


@pytest.mark.xfail(
    reason="NGHI LỖI: trả None thay vì False, không phải kiểu bool",
    strict=True,
)
def test_U311_BB_03():
    assert event_uses_feedback(AnonymousUser(), None) is False
