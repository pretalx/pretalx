"""V2-136 (ScheduleViewSet.get_queryset) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.event`, `self.request.user.has_perm("schedule.orga_view_schedule", self.event)` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.api.views.schedule import ScheduleViewSet


def _make_view(*, event, has_perm=False, queryset="default_qs"):
    user = SimpleNamespace(has_perm=MagicMock(return_value=has_perm))
    return SimpleNamespace(
        event=event,
        queryset=queryset,
        request=SimpleNamespace(user=user),
    )


def test_V2_136_BB_01_no_event_returns_default_queryset():
    view = _make_view(event=None, queryset="default_qs")
    assert ScheduleViewSet.get_queryset(view) == "default_qs"


def test_V2_136_BB_02_event_with_orga_perm_returns_all():
    schedules = SimpleNamespace(
        all=MagicMock(return_value="all_schedules"),
        filter=MagicMock(return_value="filtered"),
    )
    event = SimpleNamespace(current_schedule=SimpleNamespace(pk=5), schedules=schedules)
    view = _make_view(event=event, has_perm=True)
    assert ScheduleViewSet.get_queryset(view) == "all_schedules"
    view.request.user.has_perm.assert_called_once_with("schedule.orga_view_schedule", event)
    schedules.filter.assert_not_called()


def test_V2_136_BB_03_event_without_perm_filters_current_schedule():
    schedules = SimpleNamespace(
        all=MagicMock(return_value="all_schedules"),
        filter=MagicMock(return_value="current_only"),
    )
    event = SimpleNamespace(current_schedule=SimpleNamespace(pk=5), schedules=schedules)
    view = _make_view(event=event, has_perm=False)
    assert ScheduleViewSet.get_queryset(view) == "current_only"
    schedules.filter.assert_called_once_with(pk=5)


def test_V2_136_BB_04_event_without_perm_and_no_current_schedule():
    schedules = SimpleNamespace(
        all=MagicMock(return_value="all_schedules"),
        filter=MagicMock(return_value="empty_qs"),
    )
    event = SimpleNamespace(current_schedule=None, schedules=schedules)
    view = _make_view(event=event, has_perm=False)
    assert ScheduleViewSet.get_queryset(view) == "empty_qs"
    schedules.filter.assert_called_once_with(pk=None)
