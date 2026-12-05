"""V2-266 (PretalxTable.configure_export) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `columns`, `ordering` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-266 (PretalxTable.configure_export) — Bộ test Biên & Cận biên
from types import SimpleNamespace
import pytest
from django_tables2.utils import OrderByTuple
from pretalx.common.tables.table import PretalxTable


pytestmark = pytest.mark.unit


def _make_table(default_cols):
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
    fake, calls = _make_table(["code"])
    PretalxTable.configure_export(fake, [], ordering=[])
    assert calls["set_columns"] == ["code"]
    assert calls["applied"] is None
    assert fake._ordering_applied is False


def test_V2_266_BB_05():
    fake, calls = _make_table(["code"])
    PretalxTable.configure_export(fake, ["title"], ordering=["title"])
    assert calls["set_columns"] == ["title"]
    assert calls["applied"] == ["title"]
    assert fake._order_by == OrderByTuple(["title"])
    assert fake._ordering_applied is True
