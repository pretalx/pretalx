"""V2-100 (get_option_count_help_text) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: min_number, max_number, text (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U147 (get_option_count_help_text) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('text, min_number, max_number, expected', [('Pick', None, None, 'Pick'), ('Pick', 2, 4, 'Pick Please select between 2 and 4 options.'), (None, 1, None, 'Please select at least 1 options.'), ('', 0, 4, 'Please select at most 4 options.')], ids=['U147-BB-01', 'U147-BB-02', 'U147-BB-03', 'U147-BB-04'])
def test_get_option_count_help_text(text, min_number, max_number, expected):
    assert get_option_count_help_text(text, min_number, max_number) == expected
