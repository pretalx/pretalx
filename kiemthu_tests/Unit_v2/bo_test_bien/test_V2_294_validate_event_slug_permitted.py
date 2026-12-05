# Biến đầu vào được kiểm thử: `value`
# Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm)
"""V2-294 · validate_event_slug_permitted — Bộ test Giá trị biên & Cận biên (BVA)."""

import pytest
from django.core.exceptions import ValidationError

from pretalx.event.models.event import validate_event_slug_permitted


def test_V2_294_BB_04_boundary_empty_string():
    """V2-294-BB-04 (Biên): độ dài 0 ('') -> không bị cấm."""
    assert validate_event_slug_permitted("") is None


def test_V2_294_BB_05_boundary_len1_forbidden_p():
    """V2-294-BB-05 (Biên): độ dài 1 ('p') -> ValidationError."""
    with pytest.raises(ValidationError) as exc_info:
        validate_event_slug_permitted("p")
    assert exc_info.value.code == "invalid"
    assert exc_info.value.params == {"value": "p"}


def test_V2_294_BB_06_near_boundary_len1_permitted():
    """V2-294-BB-06 (Cận biên): độ dài 1 ('a') -> hợp lệ."""
    assert validate_event_slug_permitted("a") is None


def test_V2_294_BB_07_near_boundary_len2_permitted():
    """V2-294-BB-07 (Cận biên): độ dài 2 ('pp') -> hợp lệ."""
    assert validate_event_slug_permitted("pp") is None
