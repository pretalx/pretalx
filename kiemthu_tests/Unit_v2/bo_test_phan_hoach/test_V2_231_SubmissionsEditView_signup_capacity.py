# V2-231 (SubmissionsEditView.signup_capacity) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest

from pretalx.cfp.views.user import SubmissionsEditView

pytestmark = pytest.mark.unit


def _make_view(signup_enabled, effective_signup_capacity):
    view = SubmissionsEditView()
    view.__dict__["signup_enabled"] = signup_enabled
    view.object = SimpleNamespace(effective_signup_capacity=effective_signup_capacity)
    return view


def test_V2_231_BB_01_signup_disabled_returns_none():
    view = _make_view(signup_enabled=False, effective_signup_capacity=50)
    assert view.signup_capacity is None


def test_V2_231_BB_02_signup_enabled_returns_integer_capacity():
    view = _make_view(signup_enabled=True, effective_signup_capacity=50)
    assert view.signup_capacity == 50


def test_V2_231_BB_03_signup_enabled_returns_none_when_unlimited():
    view = _make_view(signup_enabled=True, effective_signup_capacity=None)
    assert view.signup_capacity is None
