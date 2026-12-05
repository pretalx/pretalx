"""V2-259 (JSONSerializer.render) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `table` (`export_column_names()`, `as_values()`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-259 (JSONSerializer.render) — Bộ test Biên & Cận biên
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
