"""V2-093 (guess_schedule_version) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `event.current_schedule.version` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-093 (guess_schedule_version) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace

import pytest

from pretalx.schedule.domain.release import guess_schedule_version

pytestmark = pytest.mark.unit


def _make_event(version):
    return SimpleNamespace(current_schedule=SimpleNamespace(version=version))


def test_V2_093_BB_07_empty_version_string():
    assert guess_schedule_version(_make_event("")) == ""


@pytest.mark.xfail(
    strict=True,
    reason="NGHI LỖI: version='0' không có dấu phân cách nên separator bị rò thành '_', trả về '_1' thay vì '1'",
)
def test_V2_093_BB_08_single_digit_zero_no_separator():
    assert guess_schedule_version(_make_event("0")) == "1"


def test_V2_093_BB_09_empty_suffix_after_separator():
    assert guess_schedule_version(_make_event("1.")) == ""


def test_V2_093_BB_10_zero_suffix_after_separator():
    assert guess_schedule_version(_make_event("1.0")) == "1.1"


def test_V2_093_BB_11_carry_from_9_to_10():
    assert guess_schedule_version(_make_event("0.9")) == "0.10"
