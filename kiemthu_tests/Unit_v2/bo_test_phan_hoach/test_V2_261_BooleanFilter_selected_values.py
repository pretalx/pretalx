"""V2-261 (BooleanFilter.selected_values) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `value` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-261 (BooleanFilter.selected_values) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common.tables.filters import BooleanFilter, EMPTY_VALUE


pytestmark = pytest.mark.unit


def test_V2_261_BB_01():
    assert BooleanFilter.selected_values(SimpleNamespace(), None) == [EMPTY_VALUE]


def test_V2_261_BB_02():
    assert BooleanFilter.selected_values(SimpleNamespace(), True) == ["true"]


def test_V2_261_BB_03():
    assert BooleanFilter.selected_values(SimpleNamespace(), False) == ["false"]


def test_V2_261_BB_04():
    assert BooleanFilter.selected_values(SimpleNamespace(), 0) == ["false"]
