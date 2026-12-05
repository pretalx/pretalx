"""V2-161 (PretalxTable.configuration_form) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.available_columns` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace

from pretalx.common.tables import table as table_mod
from pretalx.common.tables.table import PretalxTable


def test_v2_161_bb_06_boundary_zero_available_columns(monkeypatch):
    monkeypatch.setattr(table_mod, "TablePreferencesForm", lambda table: ("form", table))
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=[],
        available_columns=[],
    )
    assert PretalxTable.configuration_form.func(tbl) is None


def test_v2_161_bb_07_boundary_one_available_column(monkeypatch):
    monkeypatch.setattr(table_mod, "TablePreferencesForm", lambda table: ("form", table))
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=[],
        available_columns=["col1"],
    )
    assert PretalxTable.configuration_form.func(tbl) == ("form", tbl)
