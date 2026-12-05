"""V2-239 (CssField.bound_data) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.disabled`, `data` (khi `disabled=False`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-239 (CssField.bound_data) — Bộ test Phân hoạch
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
