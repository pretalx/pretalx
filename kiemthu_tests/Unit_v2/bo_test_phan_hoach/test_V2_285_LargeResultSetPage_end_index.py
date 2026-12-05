# V2-285 (LargeResultSetPage.end_index) — Bộ test Phân hoạch
from types import SimpleNamespace

from pretalx.common.views.pagination import LargeResultSetPage


def test_V2_285_BB_01_empty_object_list_returns_zero():
    page = SimpleNamespace(object_list=[], start_index=lambda: 1)
    assert LargeResultSetPage.end_index(page) == 0


def test_V2_285_BB_02_non_empty_first_page():
    page = SimpleNamespace(object_list=["a", "b", "c"], start_index=lambda: 1)
    assert LargeResultSetPage.end_index(page) == 3


def test_V2_285_BB_03_non_empty_subsequent_page():
    page = SimpleNamespace(object_list=["x", "y"], start_index=lambda: 11)
    assert LargeResultSetPage.end_index(page) == 12
