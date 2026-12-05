"""V2-298 (validate_team_has_permission) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): data
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from django.core.exceptions import ValidationError
from pretalx.event.validators.team import (
    TEAM_PERMISSION_FIELDS,
    validate_team_has_permission,
)

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
