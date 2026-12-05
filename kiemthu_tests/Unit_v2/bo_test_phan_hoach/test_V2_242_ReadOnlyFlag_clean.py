# V2-242 (ReadOnlyFlag.clean) — Bộ test Phân hoạch
import pytest
from django import forms

from pretalx.common.forms.mixins import ReadOnlyFlag

pytestmark = pytest.mark.unit


class _BaseForm:
    def __init__(self):
        self.fields = {}
        self.super_cleaned = False

    def clean(self):
        self.super_cleaned = True
        return {"name": "ok"}


class _DummyForm(ReadOnlyFlag, _BaseForm):
    pass


def test_V2_242_BB_01_read_only_raises_validation_error():
    form = _DummyForm(read_only=True)
    with pytest.raises(forms.ValidationError, match="You are trying to change read-only data."):
        form.clean()
    assert form.super_cleaned is False


def test_V2_242_BB_02_editable_delegates_to_super_clean():
    form = _DummyForm(read_only=False)
    assert form.clean() == {"name": "ok"}
    assert form.super_cleaned is True
