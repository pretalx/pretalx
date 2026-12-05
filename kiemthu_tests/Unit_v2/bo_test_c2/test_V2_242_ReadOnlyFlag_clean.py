# V2-242 (ReadOnlyFlag.clean) — Bộ test Hộp trắng (C2)
import pytest
from django import forms

from pretalx.common.forms.mixins import ReadOnlyFlag

pytestmark = pytest.mark.unit


class _BaseForm:
    def __init__(self):
        self.fields = {}

    def clean(self):
        return {"cleaned": True}


class _DummyForm(ReadOnlyFlag, _BaseForm):
    pass


def test_V2_242_C2_branch_L36_true_read_only():
    """Nhánh L36→L37 (Đúng): self.read_only là True -> ném forms.ValidationError."""
    form = _DummyForm(read_only=True)
    with pytest.raises(forms.ValidationError) as exc_info:
        form.clean()
    assert "You are trying to change read-only data." in str(exc_info.value)


def test_V2_242_C2_branch_L36_false_not_read_only():
    """Nhánh L36→L38 (Sai): self.read_only là False -> trả về super().clean()."""
    form = _DummyForm(read_only=False)
    assert form.clean() == {"cleaned": True}
