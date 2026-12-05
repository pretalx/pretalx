# V2-239 (CssField.bound_data) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest

from pretalx.common.forms.fields import CssField

pytestmark = pytest.mark.unit


def test_V2_239_C2_branch_L245_true_disabled():
    """Nhánh L245→L246 (Đúng): self.disabled là True -> trả về initial."""
    called = []
    field = SimpleNamespace(
        disabled=True,
        _unpack=lambda d: called.append(d) or (None, ""),
    )
    assert CssField.bound_data(field, ["u", "t"], "initial_val") == "initial_val"
    assert called == []


def test_V2_239_C2_branch_L245_false_enabled():
    """Nhánh L245→L247 (Sai): self.disabled là False -> gọi _unpack và trả về [initial, text]."""
    received = []

    def fake_unpack(d):
        received.append(d)
        return ("file_obj", "h1 { color: blue; }")

    field = SimpleNamespace(disabled=False, _unpack=fake_unpack)
    res = CssField.bound_data(field, "raw_data", "initial_val")
    assert received == ["raw_data"]
    assert res == ["initial_val", "h1 { color: blue; }"]
