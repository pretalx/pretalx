"""V2-100 (get_option_count_help_text) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: min_number, max_number (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U147 (get_option_count_help_text) — Bộ test Biên & Cận biên


import pytest


from django.core.exceptions import ValidationError


from pretalx.submission.validators.question import (
    get_option_count_help_text,
    validate_option_count,
)


from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


@pytest.mark.parametrize('text, min_number, max_number, expected', [('', 2, 2, 'Please select exactly 2 options.'), ('Pick', 2, 3, 'Pick Please select between 2 and 3 options.')], ids=['U147-BB-05', 'U147-BB-06'])
def test_get_option_count_help_text(text, min_number, max_number, expected):
    assert get_option_count_help_text(text, min_number, max_number) == expected


@pytest.mark.xfail(reason="NGHI LỖI: không kiểm tra min>max", strict=True)
def test_U147_BB_07():
    assert get_option_count_help_text("", 3, 2) != "Please select between 3 and 2 options."
