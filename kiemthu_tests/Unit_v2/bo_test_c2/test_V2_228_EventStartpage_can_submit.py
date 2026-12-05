# V2-228 (EventStartpage.can_submit) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.cfp.views.event import EventStartpage

pytestmark = pytest.mark.unit


def _make_view(is_open, access_code):
    view = object.__new__(EventStartpage)
    view.request = SimpleNamespace(
        event=SimpleNamespace(
            cfp=SimpleNamespace(is_open_without_access_code=is_open)
        )
    )
    view.access_code = access_code
    return view


def test_v2_228_c2_branch_l60_true_returns_true():
    """Nhánh L60->L61 (Đúng): is_open_without_access_code=True -> trả về True."""
    view = _make_view(is_open=True, access_code=None)
    assert view.can_submit() is True


def test_v2_228_c2_branch_l60_false_with_valid_code():
    """Nhánh L60->L62 (Sai): access_code hợp lệ -> trả về True."""
    view = _make_view(is_open=False, access_code=SimpleNamespace(is_valid=True))
    assert view.can_submit() is True


def test_v2_228_c2_branch_l60_false_with_invalid_or_none_code():
    """Nhánh L60->L62 (Sai): access_code là None hoặc is_valid=False -> trả về False."""
    assert _make_view(is_open=False, access_code=None).can_submit() is False
    assert (
        _make_view(is_open=False, access_code=SimpleNamespace(is_valid=False)).can_submit()
        is False
    )
