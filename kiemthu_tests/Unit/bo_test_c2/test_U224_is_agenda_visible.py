# U224 (is_agenda_visible) — Bộ test Hộp trắng (C2)
import pytest
from django_scopes import scope
from pretalx.agenda.rules import event_uses_feedback, is_agenda_visible
from tests.factories import EventFactory, ScheduleFactory


pytestmark = [pytest.mark.unit, pytest.mark.django_db]


@pytest.mark.parametrize(
    ("is_public", "show_schedule", "has_schedule", "expected"),
    (
        (True, True, True, True),
        (False, True, True, False),
        (True, False, True, False),
        (True, True, False, False),
    ),
)
def test_is_agenda_visible_branches(
    is_public, show_schedule, has_schedule, expected
):
    event = EventFactory(
        is_public=is_public,
        feature_flags={"show_schedule": show_schedule},
    )
    if has_schedule:
        ScheduleFactory(version="v1", event=event)

    with scope(event=event):
        assert is_agenda_visible(None, event) is expected


def test_is_agenda_visible_when_wrapped_object_has_no_event():
    class ObjectWithoutEvent:
        event = None

    assert is_agenda_visible(None, ObjectWithoutEvent()) is False
