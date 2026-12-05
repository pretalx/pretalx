# U386 (active_schedule_pks) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.schedule.domain.room import active_schedule_pks


pytestmark = pytest.mark.unit


def test_active_schedule_pks_without_current_schedule():
    event = SimpleNamespace(
        wip_schedule=SimpleNamespace(pk=10),
        current_schedule=None,
    )

    assert active_schedule_pks(event) == [10]


def test_active_schedule_pks_with_current_schedule():
    event = SimpleNamespace(
        wip_schedule=SimpleNamespace(pk=10),
        current_schedule=SimpleNamespace(pk=20),
    )

    assert active_schedule_pks(event) == [10, 20]
