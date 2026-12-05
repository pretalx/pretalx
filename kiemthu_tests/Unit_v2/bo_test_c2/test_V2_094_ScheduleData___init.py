# V2-094 (ScheduleData.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.common.exporter import BaseExporter
from pretalx.schedule.interfaces.exporters import ScheduleData

pytestmark = pytest.mark.unit


@pytest.fixture
def stub_base_init(monkeypatch):
    calls = []
    monkeypatch.setattr(BaseExporter, "__init__", lambda self, schedule: calls.append(schedule))
    return calls


def test_c2_all_branches_true(stub_base_init):
    """Phủ nhánh L43->L44, L45->L46, L47->L48, L49->L50 (đều Đúng)."""
    schedule = SimpleNamespace(pk=10)
    obj = ScheduleData(
        schedule,
        with_accepted=True,
        with_breaks=False,
        talks_filter={"state": "accepted"},
        with_tags=True,
    )

    assert stub_base_init == [schedule]
    assert obj.__dict__["with_tags"] is True
    assert obj.__dict__["with_accepted"] is True
    assert obj.__dict__["with_breaks"] is False
    assert obj.__dict__["talks_filter"] == {"state": "accepted"}


def test_c2_all_branches_false(stub_base_init):
    """Phủ nhánh L43->L45, L45->L47, L47->L49, L49->thoát hàm (đều Sai)."""
    schedule = SimpleNamespace(pk=11)
    obj = ScheduleData(schedule)

    assert stub_base_init == [schedule]
    assert obj.__dict__ == {}
