# V2-231 (SubmissionsEditView.signup_capacity) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest

from pretalx.cfp.views.user import SubmissionsEditView

pytestmark = pytest.mark.unit


def test_V2_231_C2_branch_L516_true_signup_disabled():
    """Nhánh L516→L517 (Đúng): not self.signup_enabled là True -> trả về None."""
    view = SubmissionsEditView()
    view.__dict__["signup_enabled"] = False
    assert view.signup_capacity is None


def test_V2_231_C2_branch_L516_false_signup_enabled():
    """Nhánh L516→L518 (Sai): self.signup_enabled là True -> trả về self.object.effective_signup_capacity."""
    view = SubmissionsEditView()
    view.__dict__["signup_enabled"] = True
    view.object = SimpleNamespace(effective_signup_capacity=42)
    assert view.signup_capacity == 42
