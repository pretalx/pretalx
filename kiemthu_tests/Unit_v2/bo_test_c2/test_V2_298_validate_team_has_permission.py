"""V2-298 · validate_team_has_permission — Bộ test Hộp trắng C2 (100% nhánh)."""

import pytest
from django.core.exceptions import ValidationError

from pretalx.event.validators.team import validate_team_has_permission


def test_V2_298_C2_branch_L18_true_no_permission():
    """Nhánh C2 #1: L18→L19 (Đúng: không có quyền nào truthy -> raise ValidationError)."""
    with pytest.raises(ValidationError):
        validate_team_has_permission({})


def test_V2_298_C2_branch_L18_false_has_permission():
    """Nhánh C2 #2: L18→thoát hàm (Sai: có ít nhất 1 quyền truthy -> return None)."""
    assert validate_team_has_permission({"can_change_submissions": True}) is None
