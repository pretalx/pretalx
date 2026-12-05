# Biến đầu vào được kiểm thử: `data`
# Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm)
"""V2-298 · validate_team_has_permission — Bộ test Giá trị biên & Cận biên (BVA)."""

import pytest
from django.core.exceptions import ValidationError

from pretalx.event.validators.team import (
    TEAM_PERMISSION_FIELDS,
    validate_team_has_permission,
)


def test_V2_298_BB_04_boundary_zero_permissions():
    """V2-298-BB-04 (Biên): 0 quyền bật -> ValidationError."""
    with pytest.raises(ValidationError, match="Please pick at least one permission"):
        validate_team_has_permission({})


def test_V2_298_BB_05_boundary_one_permission():
    """V2-298-BB-05 (Biên): 1 quyền bật -> hợp lệ."""
    assert validate_team_has_permission({TEAM_PERMISSION_FIELDS[0]: True}) is None


def test_V2_298_BB_06_near_boundary_two_permissions():
    """V2-298-BB-06 (Cận biên): 2 quyền bật -> hợp lệ."""
    data = {field: True for field in TEAM_PERMISSION_FIELDS[:2]}
    assert validate_team_has_permission(data) is None


def test_V2_298_BB_07_near_boundary_five_permissions():
    """V2-298-BB-07 (Cận biên): 5 quyền bật (max - 1) -> hợp lệ."""
    data = {field: True for field in TEAM_PERMISSION_FIELDS[:5]}
    assert validate_team_has_permission(data) is None


def test_V2_298_BB_08_boundary_six_permissions():
    """V2-298-BB-08 (Biên): 6 quyền bật (max) -> hợp lệ."""
    data = {field: True for field in TEAM_PERMISSION_FIELDS}
    assert validate_team_has_permission(data) is None
