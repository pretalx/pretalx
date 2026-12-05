# Biến đầu vào được kiểm thử: `data`
# Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm)
"""V2-298 · validate_team_has_permission — Bộ test Phân hoạch (Black-box)."""

import pytest
from django.core.exceptions import ValidationError

from pretalx.event.validators.team import (
    TEAM_PERMISSION_FIELDS,
    validate_team_has_permission,
)


def test_V2_298_BB_01_has_at_least_one_permission():
    """V2-298-BB-01: có ít nhất 1 quyền bật -> trả về None."""
    assert (
        validate_team_has_permission({"is_reviewer": True, "can_create_events": False})
        is None
    )


def test_V2_298_BB_02_all_permissions_false():
    """V2-298-BB-02: tất cả 6 quyền đều False -> ValidationError."""
    data = {field: False for field in TEAM_PERMISSION_FIELDS}
    with pytest.raises(ValidationError, match="Please pick at least one permission"):
        validate_team_has_permission(data)


def test_V2_298_BB_03_unrelated_keys_only():
    """V2-298-BB-03: chỉ chứa khóa ngoài TEAM_PERMISSION_FIELDS -> ValidationError."""
    with pytest.raises(ValidationError, match="Please pick at least one permission"):
        validate_team_has_permission({"name": "Reviewers"})
