"""V2-294 · validate_event_slug_permitted — Bộ test Hộp trắng C2 (100% nhánh)."""

import pytest
from django.core.exceptions import ValidationError

from pretalx.event.models.event import validate_event_slug_permitted


def test_V2_294_C2_branch_L79_true_forbidden():
    """Nhánh C2 #1: L79→L80 (Đúng: value.lower() in forbidden -> raise ValidationError)."""
    with pytest.raises(ValidationError) as exc_info:
        validate_event_slug_permitted("404")
    assert exc_info.value.code == "invalid"


def test_V2_294_C2_branch_L79_false_permitted():
    """Nhánh C2 #2: L79→thoát hàm (Sai: value.lower() not in forbidden -> return None)."""
    assert validate_event_slug_permitted("conf2026") is None
