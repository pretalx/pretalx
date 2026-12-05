# V2-285 (LargeResultSetPage.end_index) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from pretalx.common.views.pagination import LargeResultSetPage

pytestmark = pytest.mark.unit


def test_c2_branch_empty_object_list():
    # Phủ nhánh L29→L30 (Đúng)
    page = SimpleNamespace(object_list=[], start_index=lambda: 1)
    assert LargeResultSetPage.end_index(page) == 0


def test_c2_branch_non_empty_object_list():
    # Phủ nhánh L29→L31 (Sai)
    page = SimpleNamespace(object_list=[1, 2, 3, 4], start_index=lambda: 5)
    assert LargeResultSetPage.end_index(page) == 8
