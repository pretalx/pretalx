# U302 (get_full_notifications) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.schedule.domain.notifications import get_full_notifications


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("current_schedule", "speaker"),
    (
        (None, SimpleNamespace(pk=1)),
        (SimpleNamespace(scheduled_talks=None), None),
    ),
)
def test_get_full_notifications_returns_empty_without_schedule_or_speaker(
    current_schedule, speaker
):
    event = SimpleNamespace(current_schedule=current_schedule)

    assert get_full_notifications(speaker, event) == {"create": [], "update": []}


def test_get_full_notifications_filters_scheduled_talks_for_speaker():
    speaker = SimpleNamespace(pk=42)
    filtered_talks = [SimpleNamespace(pk=1)]
    calls = []

    class _DummyTalks:
        def filter(self, **kwargs):
            calls.append(kwargs)
            return filtered_talks

    event = SimpleNamespace(
        current_schedule=SimpleNamespace(scheduled_talks=_DummyTalks())
    )

    result = get_full_notifications(speaker, event)

    assert result == {"create": filtered_talks, "update": []}
    assert calls == [{"submission__speakers": speaker}]
