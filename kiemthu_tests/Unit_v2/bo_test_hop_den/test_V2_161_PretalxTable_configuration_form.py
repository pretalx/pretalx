"""V2-161 (PretalxTable.configuration_form) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.available_columns
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.configurable, self.default_columns
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.common.tables import table as table_mod
from pretalx.common.tables.table import PretalxTable

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _patch_form(monkeypatch):
    created = []

    def fake_form(table):
        obj = ("form", table)
        created.append(obj)
        return obj

    monkeypatch.setattr(table_mod, "TablePreferencesForm", fake_form)
    return created

def test_v2_161_bb_01_not_configurable(monkeypatch):
    created = _patch_form(monkeypatch)
    tbl = SimpleNamespace(
        configurable=False,
        default_columns=["title"],
        available_columns=["col1"],
    )
    assert PretalxTable.configuration_form.func(tbl) is None
    assert created == []

def test_v2_161_bb_02_no_default_and_no_available_columns(monkeypatch):
    created = _patch_form(monkeypatch)
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=[],
        available_columns=[],
    )
    assert PretalxTable.configuration_form.func(tbl) is None
    assert created == []

def test_v2_161_bb_03_only_default_columns(monkeypatch):
    _patch_form(monkeypatch)
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=["title"],
        available_columns=[],
    )
    assert PretalxTable.configuration_form.func(tbl) == ("form", tbl)

def test_v2_161_bb_04_only_available_columns(monkeypatch):
    _patch_form(monkeypatch)
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=[],
        available_columns=["extra"],
    )
    assert PretalxTable.configuration_form.func(tbl) == ("form", tbl)

def test_v2_161_bb_05_both_default_and_available_columns(monkeypatch):
    _patch_form(monkeypatch)
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=["title"],
        available_columns=["extra"],
    )
    assert PretalxTable.configuration_form.func(tbl) == ("form", tbl)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
