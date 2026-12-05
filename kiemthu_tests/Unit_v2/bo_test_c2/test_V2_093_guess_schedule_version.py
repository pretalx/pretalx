# V2-093 (guess_schedule_version) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.schedule.domain.release import guess_schedule_version

pytestmark = pytest.mark.unit


def test_c2_L27_true_no_current_schedule():
    """Phủ nhánh L27->L28 (Đúng)."""
    event = SimpleNamespace(current_schedule=None)
    assert guess_schedule_version(event) == "0.1"


def test_c2_L27_false_L33_loop_L34_false_then_true_L37_true():
    """Phủ nhánh L27->L30 (Sai), L33->L34 (lặp), L34->L33 (Sai với ','), L34->L35 (Đúng với '.'), L37->L38 (Đúng)."""
    event = SimpleNamespace(current_schedule=SimpleNamespace(version="2.3"))
    assert guess_schedule_version(event) == "2.4"


def test_c2_L33_exit_without_break_L37_false():
    """Phủ nhánh L33->L37 (thoát vòng lặp khi không tìm thấy dấu phân cách) và L37->L40 (Sai)."""
    event = SimpleNamespace(current_schedule=SimpleNamespace(version="alpha"))
    assert guess_schedule_version(event) == ""


def test_c2_L34_true_L37_false_non_digit_suffix():
    """Phủ nhánh L34->L35 (Đúng) kết hợp L37->L40 (Sai)."""
    event = SimpleNamespace(current_schedule=SimpleNamespace(version="v1-beta"))
    assert guess_schedule_version(event) == ""
