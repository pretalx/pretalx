"""V2-116 (collect_signal) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `signal` (kết quả `send_robust(**kwargs)`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-116 (collect_signal) — Bộ test Giá trị biên & Cận biên
from types import SimpleNamespace
import pytest

from pretalx.orga.context_processors import collect_signal

pytestmark = pytest.mark.unit


def _make_signal(responses):
    return SimpleNamespace(send_robust=lambda **kwargs: responses)


def test_V2_116_BB_07():
    assert collect_signal(_make_signal([]), {}) == []


def test_V2_116_BB_08():
    assert collect_signal(_make_signal([("r1", "only")]), {}) == ["only"]


def test_V2_116_BB_09():
    assert collect_signal(_make_signal([("r1", "first"), ("r2", "second")]), {}) == [
        "first",
        "second",
    ]


def test_V2_116_BB_10():
    assert collect_signal(_make_signal([("r1", [])]), {}) == []


def test_V2_116_BB_11():
    assert collect_signal(_make_signal([("r1", ["x"])]), {}) == ["x"]


def test_V2_116_BB_12():
    assert collect_signal(_make_signal([("r1", ["x", KeyError("k")])]), {}) == ["x"]
