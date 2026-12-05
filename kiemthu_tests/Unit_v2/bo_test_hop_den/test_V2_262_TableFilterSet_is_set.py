"""V2-262 (TableFilterSet.is_set) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): name / self.filters, trạng thái table_filter & self.values[name]
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
