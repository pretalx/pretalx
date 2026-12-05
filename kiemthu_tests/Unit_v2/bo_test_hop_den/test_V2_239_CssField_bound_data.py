"""V2-239 (CssField.bound_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.disabled, data (khi disabled=False)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.common.forms.fields import CssField

pytestmark = pytest.mark.unit

def test_V2_239_BB_01_disabled_returns_initial():
    field = SimpleNamespace(
        disabled=True,
        _unpack=lambda data: (_ for _ in ()).throw(AssertionError("should not unpack")),
    )
    assert CssField.bound_data(field, [None, "body{}"], "init.css") == "init.css"

def test_V2_239_BB_02_enabled_returns_initial_and_unpacked_text():
    field = SimpleNamespace(
        disabled=False,
        _unpack=lambda data: (data[0], data[1]),
    )
    assert CssField.bound_data(field, [None, "body { color: red; }"], "init.css") == [
        "init.css",
        "body { color: red; }",
    ]

def test_V2_239_BB_03_enabled_empty_text():
    field = SimpleNamespace(
        disabled=False,
        _unpack=lambda data: (None, ""),
    )
    assert CssField.bound_data(field, [None, ""], None) == [None, ""]
