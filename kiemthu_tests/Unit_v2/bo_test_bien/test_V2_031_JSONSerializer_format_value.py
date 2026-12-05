"""V2-031 (JSONSerializer.format_value) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `value` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-031 (JSONSerializer.format_value) — Bộ test Biên & Cận biên
from decimal import Decimal

import pytest

from pretalx.common.tables.export import JSONSerializer

pytestmark = pytest.mark.unit


class _StubSerializer(JSONSerializer):
    def __init__(self, locale=None):
        self.locale = locale


def test_V2_031_BB_09_empty_list():
    assert _StubSerializer().format_value([]) == []


def test_V2_031_BB_10_single_item_list():
    assert _StubSerializer().format_value([Decimal("0.01")]) == ["0.01"]


def test_V2_031_BB_11_empty_set():
    assert _StubSerializer().format_value(set()) == []


def test_V2_031_BB_12_single_item_set():
    assert _StubSerializer().format_value({1}) == [1]
