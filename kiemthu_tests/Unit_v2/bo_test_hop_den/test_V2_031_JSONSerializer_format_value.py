"""V2-031 (JSONSerializer.format_value) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): value
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.locale
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from decimal import Decimal
import pytest
from i18nfield.strings import LazyI18nString
from pretalx.common.tables import export as export_mod
from pretalx.common.tables.export import JSONSerializer

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

class _StubSerializer(JSONSerializer):
    def __init__(self, locale=None):
        self.locale = locale

def test_V2_031_BB_01_lazy_i18n_with_locale():
    s = _StubSerializer(locale="en")
    val = LazyI18nString({"en": "Hello"})
    res = s.format_value(val)
    assert type(res) is str
    assert res == "Hello"

def test_V2_031_BB_02_lazy_i18n_without_locale():
    s = _StubSerializer(locale=None)
    val = LazyI18nString({"en": "Hello"})
    res = s.format_value(val)
    assert res is val

def test_V2_031_BB_03_tuple_recursive():
    s = _StubSerializer()
    res = s.format_value((Decimal("1.50"), dt.date(2026, 6, 1)))
    assert res == ["1.50", "2026-06-01"]

def test_V2_031_BB_04_datetime_localized(monkeypatch):
    s = _StubSerializer()
    val = dt.datetime(2026, 6, 1, 10, 30, 0, tzinfo=dt.UTC)
    monkeypatch.setattr(export_mod, "_localize_datetime", lambda d: d)
    assert s.format_value(val) == "2026-06-01T10:30:00+00:00"

def test_V2_031_BB_05_date_and_time():
    s = _StubSerializer()
    assert s.format_value(dt.date(2026, 6, 1)) == "2026-06-01"
    assert s.format_value(dt.time(14, 5, 0)) == "14:05:00"

def test_V2_031_BB_06_decimal():
    s = _StubSerializer()
    assert s.format_value(Decimal("12.34")) == "12.34"

@pytest.mark.parametrize(
    "val",
    [None, True, 42, 3.14, "abc", {"k": 1}],
    ids=[
        "V2-031-BB-07a",
        "V2-031-BB-07b",
        "V2-031-BB-07c",
        "V2-031-BB-07d",
        "V2-031-BB-07e",
        "V2-031-BB-07f",
    ],
)
def test_V2_031_BB_07_json_primitives(val):
    s = _StubSerializer()
    assert s.format_value(val) == val

def test_V2_031_BB_08_custom_object_fallback():
    class _Obj:
        def __str__(self):
            return "custom"

    s = _StubSerializer()
    assert s.format_value(_Obj()) == "custom"

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_031_BB_09_empty_list():
    assert _StubSerializer().format_value([]) == []

def test_V2_031_BB_10_single_item_list():
    assert _StubSerializer().format_value([Decimal("0.01")]) == ["0.01"]

def test_V2_031_BB_11_empty_set():
    assert _StubSerializer().format_value(set()) == []

def test_V2_031_BB_12_single_item_set():
    assert _StubSerializer().format_value({1}) == [1]
