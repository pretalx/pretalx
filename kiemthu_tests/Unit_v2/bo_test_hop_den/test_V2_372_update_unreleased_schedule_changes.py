"""V2-372 (update_unreleased_schedule_changes) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event, value
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.schedule.domain import changes as changes_mod

from pretalx.schedule.domain.changes import update_unreleased_schedule_changes

def _make_event():
    return SimpleNamespace(
        wip_schedule=SimpleNamespace(pk=1),
        cache=SimpleNamespace(set=MagicMock()),
    )

def test_V2_372_BB_01_value_none_recomputes_and_caches(monkeypatch):
    inv_mock = MagicMock()
    bool_mock = MagicMock(return_value=True)
    monkeypatch.setattr(changes_mod, "invalidate_cached_schedule_changes", inv_mock)
    monkeypatch.setattr(changes_mod, "_get_boolean_changes", bool_mock)

    event = _make_event()
    update_unreleased_schedule_changes(event, value=None)

    inv_mock.assert_called_once_with(event.wip_schedule)
    bool_mock.assert_called_once_with(event.wip_schedule)
    event.cache.set.assert_called_once_with("has_unreleased_schedule_changes", True, 24 * 60 * 60)

def test_V2_372_BB_02_value_true_skips_recompute(monkeypatch):
    inv_mock = MagicMock()
    bool_mock = MagicMock()
    monkeypatch.setattr(changes_mod, "invalidate_cached_schedule_changes", inv_mock)
    monkeypatch.setattr(changes_mod, "_get_boolean_changes", bool_mock)

    event = _make_event()
    update_unreleased_schedule_changes(event, value=True)

    inv_mock.assert_not_called()
    bool_mock.assert_not_called()
    event.cache.set.assert_called_once_with("has_unreleased_schedule_changes", True, 24 * 60 * 60)

def test_V2_372_BB_03_value_false_skips_recompute(monkeypatch):
    inv_mock = MagicMock()
    bool_mock = MagicMock()
    monkeypatch.setattr(changes_mod, "invalidate_cached_schedule_changes", inv_mock)
    monkeypatch.setattr(changes_mod, "_get_boolean_changes", bool_mock)

    event = _make_event()
    update_unreleased_schedule_changes(event, value=False)

    inv_mock.assert_not_called()
    bool_mock.assert_not_called()
    event.cache.set.assert_called_once_with("has_unreleased_schedule_changes", False, 24 * 60 * 60)

def test_V2_372_BB_04_event_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        update_unreleased_schedule_changes(None, value=True)
