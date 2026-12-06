"""V2-266 (PretalxTable.configure_export) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): columns, ordering
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django_tables2.utils import OrderByTuple
from pretalx.common.tables.table import PretalxTable

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_table(default_cols, validated_ordering=None):
    calls = {"set_columns": None, "prefetched": False, "validated": None, "applied": None}

    def set_columns(cols):
        calls["set_columns"] = cols

    def prefetch():
        calls["prefetched"] = True

    def validate(ord_list):
        calls["validated"] = ord_list
        return ord_list if validated_ordering is None else validated_ordering

    def apply_ord(data, ord_list):
        calls["applied"] = (data, ord_list)
        return list(reversed(data))

    fake = SimpleNamespace(
        for_export=False,
        default_export_columns=default_cols,
        data=SimpleNamespace(data=[1, 2]),
        _order_by=None,
        _ordering_applied=False,
        _set_columns=set_columns,
        _prefetch_column_data=prefetch,
        _validate_ordering=validate,
        _apply_ordering=apply_ord,
    )
    return fake, calls

def test_V2_266_BB_01():
    fake, calls = _make_table(["id"])
    PretalxTable.configure_export(fake, ["title", "state"], ordering=None)
    assert fake.for_export is True
    assert calls["set_columns"] == ["title", "state"]
    assert calls["prefetched"] is True
    assert calls["validated"] == []
    assert calls["applied"] is None
    assert fake._ordering_applied is False

def test_V2_266_BB_02():
    fake, calls = _make_table(["id", "title"], validated_ordering=["-title"])
    PretalxTable.configure_export(fake, None, ordering=["-title"])
    assert fake.for_export is True
    assert calls["set_columns"] == ["id", "title"]
    assert calls["applied"] == ([1, 2], ["-title"])
    assert fake.data.data == [2, 1]
    assert fake._order_by == OrderByTuple(["-title"])
    assert fake._ordering_applied is True

def test_V2_266_BB_03():
    fake, calls = _make_table(["id"], validated_ordering=[])
    PretalxTable.configure_export(fake, ["title"], ordering=["invalid"])
    assert calls["validated"] == ["invalid"]
    assert calls["applied"] is None
    assert fake._ordering_applied is False

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_table_bva(default_cols):
    calls = {"set_columns": None, "applied": None}
    fake = SimpleNamespace(
        for_export=False,
        default_export_columns=default_cols,
        data=SimpleNamespace(data=["a", "b"]),
        _order_by=None,
        _ordering_applied=False,
        _set_columns=lambda cols: calls.__setitem__("set_columns", cols),
        _prefetch_column_data=lambda: None,
        _validate_ordering=lambda ord_list: ord_list,
        _apply_ordering=lambda data, ord_list: calls.__setitem__("applied", ord_list) or data,
    )
    return fake, calls

def test_V2_266_BB_04():
    fake, calls = _make_table_bva(["code"])
    PretalxTable.configure_export(fake, [], ordering=["-title", "state"])
    assert calls["set_columns"] == ["code"]
    assert calls["applied"] == ["-title", "state"]
    assert fake._order_by == OrderByTuple(["-title", "state"])
    assert fake._ordering_applied is True

def test_V2_266_BB_05():
    fake, calls = _make_table_bva(["code"])
    PretalxTable.configure_export(fake, ["title"], ordering=["-title", "state"])
    assert calls["set_columns"] == ["title"]
    assert calls["applied"] == ["-title", "state"]
    assert fake._order_by == OrderByTuple(["-title", "state"])
    assert fake._ordering_applied is True

def test_V2_266_BB_06():
    fake, calls = _make_table_bva(["code"])
    PretalxTable.configure_export(fake, ["title", "state"], ordering=[])
    assert calls["set_columns"] == ["title", "state"]
    assert calls["applied"] is None
    assert fake._ordering_applied is False

def test_V2_266_BB_07():
    fake, calls = _make_table_bva(["code"])
    PretalxTable.configure_export(fake, ["title", "state"], ordering=["title"])
    assert calls["set_columns"] == ["title", "state"]
    assert calls["applied"] == ["title"]
    assert fake._order_by == OrderByTuple(["title"])
    assert fake._ordering_applied is True
