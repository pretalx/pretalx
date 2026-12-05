"""V2-094 (ScheduleData.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `with_tags`, `with_accepted`, `with_breaks`, `talks_filter` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-094 (ScheduleData.__init__) — Bộ test Hộp đen (Phân hoạch)
from types import SimpleNamespace

import pytest

from pretalx.common.exporter import BaseExporter
from pretalx.schedule.interfaces.exporters import ScheduleData

pytestmark = pytest.mark.unit


@pytest.fixture
def super_calls(monkeypatch):
    calls = []

    def fake_base_init(self, event, *args, **kwargs):
        calls.append((self, event))

    monkeypatch.setattr(BaseExporter, "__init__", fake_base_init)
    return calls


def test_V2_094_BB_01_all_optional_params_none(super_calls):
    schedule = SimpleNamespace(pk=1)
    obj = ScheduleData(schedule)

    assert super_calls == [(obj, schedule)]
    assert "with_tags" not in obj.__dict__
    assert "with_accepted" not in obj.__dict__
    assert "with_breaks" not in obj.__dict__
    assert "talks_filter" not in obj.__dict__


def test_V2_094_BB_02_all_optional_params_truthy(super_calls):
    schedule = SimpleNamespace(pk=2)
    obj = ScheduleData(
        schedule,
        with_accepted=True,
        with_breaks=True,
        talks_filter={"track": 1},
        with_tags=True,
    )

    assert super_calls == [(obj, schedule)]
    assert obj.with_tags is True
    assert obj.with_accepted is True
    assert obj.with_breaks is True
    assert obj.talks_filter == {"track": 1}


def test_V2_094_BB_03_all_optional_params_falsy_but_not_none(super_calls):
    schedule = SimpleNamespace(pk=3)
    obj = ScheduleData(
        schedule,
        with_accepted=False,
        with_breaks=False,
        talks_filter={},
        with_tags=False,
    )

    assert super_calls == [(obj, schedule)]
    assert obj.__dict__["with_tags"] is False
    assert obj.__dict__["with_accepted"] is False
    assert obj.__dict__["with_breaks"] is False
    assert obj.__dict__["talks_filter"] == {}


def test_V2_094_BB_04_mixed_none_and_non_none(super_calls):
    schedule = SimpleNamespace(pk=4)
    obj = ScheduleData(schedule, with_breaks=False, with_tags=True)

    assert super_calls == [(obj, schedule)]
    assert obj.__dict__["with_tags"] is True
    assert obj.__dict__["with_breaks"] is False
    assert "with_accepted" not in obj.__dict__
    assert "talks_filter" not in obj.__dict__
