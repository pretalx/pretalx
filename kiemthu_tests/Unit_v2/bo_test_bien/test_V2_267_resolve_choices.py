"""V2-267 (resolve_choices) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `value` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-267 (resolve_choices) — Bộ test Biên & Cận biên
import pytest
from pretalx.common.templatetags.history import resolve_choices


pytestmark = pytest.mark.unit


def test_V2_267_BB_06():
    assert resolve_choices({"a": "A"}, []) == ""


def test_V2_267_BB_07():
    assert resolve_choices({"a": "A"}, ["a"]) == "A"


def test_V2_267_BB_08():
    assert resolve_choices({"a": "A", "b": "B"}, ["a", "b"]) == "A, B"
