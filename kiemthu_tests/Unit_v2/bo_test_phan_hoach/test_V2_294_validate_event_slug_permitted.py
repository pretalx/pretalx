# Biến đầu vào được kiểm thử: `value`
# Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm)
"""V2-294 · validate_event_slug_permitted — Bộ test Phân hoạch (Black-box)."""

import pytest
from django.core.exceptions import ValidationError

from pretalx.event.models.event import validate_event_slug_permitted


def test_V2_294_BB_01_permitted_slug():
    """V2-294-BB-01: slug không nằm trong danh sách cấm -> trả về None."""
    assert validate_event_slug_permitted("pycon2026") is None


def test_V2_294_BB_02_forbidden_slug_lowercase():
    """V2-294-BB-02: slug chữ thường nằm trong danh sách cấm -> ValidationError."""
    with pytest.raises(ValidationError) as exc_info:
        validate_event_slug_permitted("orga")

    err = exc_info.value
    assert err.code == "invalid"
    assert err.params == {"value": "orga"}
    assert "orga" in str(err)


def test_V2_294_BB_03_forbidden_slug_uppercase():
    """V2-294-BB-03: slug chữ hoa trùng danh sách cấm sau .lower() -> ValidationError."""
    with pytest.raises(ValidationError) as exc_info:
        validate_event_slug_permitted("API")

    err = exc_info.value
    assert err.code == "invalid"
    assert err.params == {"value": "API"}
    assert "API" in str(err)
