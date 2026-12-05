"""V2-259 (JSONSerializer.render) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): table (export_column_names(), as_values()), `table` (`export_column_names()`, `as_values()`)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): file
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import io
import json
from types import SimpleNamespace
import pytest
from pretalx.common.tables.export import JSONSerializer

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_table(names, rows):
    return SimpleNamespace(
        export_column_names=lambda: list(names),
        as_values=lambda: iter(rows),
    )

def test_V2_259_BB_01():
    buf = io.BytesIO()
    table = _make_table(["id", "name"], [["ID", "Name"]])
    JSONSerializer(event=SimpleNamespace(locales=["en"])).render(table, buf)
    assert buf.getvalue().decode("utf-8") == "[]"

def test_V2_259_BB_02():
    buf = io.BytesIO()
    table = _make_table(["id", "name"], [["ID", "Name"], [1, "Alice"]])
    JSONSerializer(event=SimpleNamespace(locales=["en"])).render(table, buf)
    raw = buf.getvalue().decode("utf-8").replace("\r\n", "\n")
    assert raw.endswith("\n]")
    assert json.loads(raw) == [{"id": 1, "name": "Alice"}]

def test_V2_259_BB_03():
    buf = io.BytesIO()
    table = _make_table(
        ["id", "name"], [["ID", "Name"], [1, "A"], [2, "B"]]
    )
    JSONSerializer(event=SimpleNamespace(locales=["en"])).render(table, buf)
    raw = buf.getvalue().decode("utf-8").replace("\r\n", "\n")
    assert ",\n" in raw
    assert json.loads(raw) == [{"id": 1, "name": "A"}, {"id": 2, "name": "B"}]

def test_V2_259_BB_04():
    buf = io.BytesIO()
    table = _make_table(["id", "name"], [["ID", "Name"], [1]])
    with pytest.raises(ValueError):
        JSONSerializer(event=SimpleNamespace(locales=["en"])).render(table, buf)

def test_V2_259_BB_05():
    buf = io.BytesIO()
    table = _make_table(["id"], [])
    with pytest.raises(StopIteration):
        JSONSerializer(event=SimpleNamespace(locales=["en"])).render(table, buf)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_259_BB_06():
    buf = io.BytesIO()
    JSONSerializer(event=SimpleNamespace(locales=["en"])).render(_make_table(["k"], [["K"]]), buf)
    assert buf.getvalue().decode("utf-8") == "[]"

def test_V2_259_BB_07():
    buf = io.BytesIO()
    JSONSerializer(event=SimpleNamespace(locales=["en"])).render(_make_table(["k"], [["K"], ["v1"]]), buf)
    raw = buf.getvalue().decode("utf-8").replace("\r\n", "\n")
    assert "},\n" not in raw
    assert json.loads(raw) == [{"k": "v1"}]

def test_V2_259_BB_08():
    buf = io.BytesIO()
    JSONSerializer(event=SimpleNamespace(locales=["en"])).render(_make_table(["k"], [["K"], ["v1"], ["v2"]]), buf)
    raw = buf.getvalue().decode("utf-8").replace("\r\n", "\n")
    assert "},\n" in raw
    assert json.loads(raw) == [{"k": "v1"}, {"k": "v2"}]
