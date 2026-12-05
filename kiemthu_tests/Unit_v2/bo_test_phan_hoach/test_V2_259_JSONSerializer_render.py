"""V2-259 (JSONSerializer.render) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `table` (`export_column_names()`, `as_values()`), `file` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-259 (JSONSerializer.render) — Bộ test Phân hoạch
import io
import json
from types import SimpleNamespace
import pytest
from pretalx.common.tables.export import JSONSerializer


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
