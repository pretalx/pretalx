from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.schedule.domain import changes as changes_mod
from pretalx.schedule.domain.changes import update_unreleased_schedule_changes


def test_V2_372_C2_branch_L348_true_value_is_none(monkeypatch):
    """Phủ nhánh L348→L349 (Đúng): value is None."""
    inv_mock = MagicMock()
    bool_mock = MagicMock(return_value=False)
    monkeypatch.setattr(changes_mod, "invalidate_cached_schedule_changes", inv_mock)
    monkeypatch.setattr(changes_mod, "_get_boolean_changes", bool_mock)

    event = SimpleNamespace(
        wip_schedule=SimpleNamespace(pk=2),
        cache=SimpleNamespace(set=MagicMock()),
    )
    update_unreleased_schedule_changes(event)

    inv_mock.assert_called_once_with(event.wip_schedule)
    bool_mock.assert_called_once_with(event.wip_schedule)
    event.cache.set.assert_called_once_with("has_unreleased_schedule_changes", False, 86400)


def test_V2_372_C2_branch_L348_false_value_is_not_none(monkeypatch):
    """Phủ nhánh L348→L351 (Sai): value is not None."""
    inv_mock = MagicMock()
    bool_mock = MagicMock()
    monkeypatch.setattr(changes_mod, "invalidate_cached_schedule_changes", inv_mock)
    monkeypatch.setattr(changes_mod, "_get_boolean_changes", bool_mock)

    event = SimpleNamespace(
        wip_schedule=SimpleNamespace(pk=3),
        cache=SimpleNamespace(set=MagicMock()),
    )
    update_unreleased_schedule_changes(event, value=True)

    inv_mock.assert_not_called()
    bool_mock.assert_not_called()
    event.cache.set.assert_called_once_with("has_unreleased_schedule_changes", True, 86400)
