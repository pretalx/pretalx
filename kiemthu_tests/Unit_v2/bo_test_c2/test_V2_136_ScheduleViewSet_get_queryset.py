from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.api.views.schedule import ScheduleViewSet


def test_V2_136_C2_branch_L99_true_no_event():
    """Phủ nhánh L99->L100 (if not self.event: Đúng)."""
    view = SimpleNamespace(event=None, queryset="base_qs")
    assert ScheduleViewSet.get_queryset(view) == "base_qs"


def test_V2_136_C2_branch_L99_false_L104_true():
    """Phủ nhánh L99->L101 (Sai) và L104->L105 (if has_perm: Đúng)."""
    schedules = SimpleNamespace(all=MagicMock(return_value="all_qs"), filter=MagicMock())
    event = SimpleNamespace(current_schedule=SimpleNamespace(pk=1), schedules=schedules)
    view = SimpleNamespace(
        event=event,
        queryset="base_qs",
        request=SimpleNamespace(user=SimpleNamespace(has_perm=MagicMock(return_value=True))),
    )
    assert ScheduleViewSet.get_queryset(view) == "all_qs"


def test_V2_136_C2_branch_L99_false_L104_false():
    """Phủ nhánh L99->L101 (Sai) và L104->L106 (if has_perm: Sai)."""
    schedules = SimpleNamespace(all=MagicMock(), filter=MagicMock(return_value="filtered_qs"))
    event = SimpleNamespace(current_schedule=None, schedules=schedules)
    view = SimpleNamespace(
        event=event,
        queryset="base_qs",
        request=SimpleNamespace(user=SimpleNamespace(has_perm=MagicMock(return_value=False))),
    )
    assert ScheduleViewSet.get_queryset(view) == "filtered_qs"
    schedules.filter.assert_called_once_with(pk=None)
