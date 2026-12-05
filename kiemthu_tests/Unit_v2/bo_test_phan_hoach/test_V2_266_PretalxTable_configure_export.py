"""V2-266 (PretalxTable.configure_export) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `columns`, `ordering` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-266 (PretalxTable.configure_export) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django_tables2.utils import OrderByTuple
from pretalx.common.tables.table import PretalxTable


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
