"""V2-100 (get_option_count_help_text) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): min_number, max_number
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): text
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from django.core.exceptions import ValidationError
from pretalx.submission.validators.question import (
    get_option_count_help_text,
    validate_option_count,
)
from tests.factories import EventFactory

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

@pytest.fixture
def event(db):
    return EventFactory()

@pytest.mark.parametrize('text, min_number, max_number, expected', [('Pick', None, None, 'Pick'), ('Pick', 2, 4, 'Pick Please select between 2 and 4 options.'), (None, 1, None, 'Please select at least 1 options.'), ('', 0, 4, 'Please select at most 4 options.')], ids=['U147-BB-01', 'U147-BB-02', 'U147-BB-03', 'U147-BB-04'])
def test_get_option_count_help_text(text, min_number, max_number, expected):
    assert get_option_count_help_text(text, min_number, max_number) == expected

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize(
    'text, min_number, max_number, expected',
    [
        ('', 2, 2, 'Please select exactly 2 options.'),
        ('Pick', 2, 3, 'Pick Please select between 2 and 3 options.'),
        ('Pick', 1, 4, 'Pick Please select between 1 and 4 options.'),
        ('Pick', None, 0, 'Pick'),
        ('', None, 1, 'Please select at most 1 options.'),
    ],
    ids=['U147-BB-05', 'U147-BB-06', 'U147-BB-08', 'U147-BB-09', 'U147-BB-10'],
)
def test_get_option_count_help_text_bva(text, min_number, max_number, expected):
    assert get_option_count_help_text(text, min_number, max_number) == expected

@pytest.mark.xfail(reason="NGHI LỖI: không kiểm tra min>max", strict=True)
def test_U147_BB_07():
    assert get_option_count_help_text("", 3, 2) != "Please select between 3 and 2 options."
