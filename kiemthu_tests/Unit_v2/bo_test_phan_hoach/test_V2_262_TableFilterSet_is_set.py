"""V2-262 (TableFilterSet.is_set) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `name` / `self.filters`, trạng thái `table_filter` & `self.values[name]` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-262 (TableFilterSet.is_set) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common.tables.filters import TableFilterSet


pytestmark = pytest.mark.unit


def _make_filter(has_value, is_default):
    return SimpleNamespace(
        has_value=lambda v: has_value,
        is_default=lambda v: is_default,
    )


def test_V2_262_BB_01():
    fs = SimpleNamespace(filters={}, values={})
    assert TableFilterSet.is_set(fs, "unknown") is False


def test_V2_262_BB_02():
    fs = SimpleNamespace(
        filters={"state": _make_filter(True, False)},
        values={"state": "acc"},
    )
    assert TableFilterSet.is_set(fs, "state") is True


def test_V2_262_BB_03():
    fs = SimpleNamespace(
        filters={"state": _make_filter(True, True)},
        values={"state": "all"},
    )
    assert TableFilterSet.is_set(fs, "state") is False


def test_V2_262_BB_04():
    fs = SimpleNamespace(
        filters={"state": _make_filter(False, False)},
        values={"state": None},
    )
    assert TableFilterSet.is_set(fs, "state") is False


def test_V2_262_BB_05():
    fs = SimpleNamespace(
        filters={"state": _make_filter(True, False)},
        values={},
    )
    with pytest.raises(KeyError):
        TableFilterSet.is_set(fs, "state")
