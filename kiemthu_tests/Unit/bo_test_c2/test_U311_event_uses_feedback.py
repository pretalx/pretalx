# U311 (event_uses_feedback) — Bộ test Hộp trắng (C2)
import pytest
from django_scopes import scope
from pretalx.agenda.rules import event_uses_feedback, is_agenda_visible
from tests.factories import EventFactory, ScheduleFactory


pytestmark = [pytest.mark.unit, pytest.mark.django_db]


@pytest.mark.parametrize(
    ("flag_value", "expected"),
    ((True, True), (False, False)),
    ids=("feedback-enabled", "feedback-disabled"),
)
def test_event_uses_feedback_flag_branches(flag_value, expected):
    event = EventFactory(feature_flags={"use_feedback": flag_value})

    assert event_uses_feedback(None, event) is expected


def test_event_uses_feedback_returns_false_without_event():
    assert not event_uses_feedback(None, None)
