# V2-268 (form_field_choices) — Bộ test Hộp trắng (C2)
from django import forms
import pytest
from pretalx.common.templatetags.history import form_field_choices


pytestmark = pytest.mark.unit


def test_V2_268_c2_non_choice_or_model_choice_branch():
    assert form_field_choices(forms.CharField()) == {}
    assert form_field_choices(forms.ModelChoiceField(queryset=None)) == {}


def test_V2_268_c2_choice_field_branch():
    field = forms.ChoiceField(choices=[("1", "One"), ("2", "Two")])
    assert form_field_choices(field) == {"1": "One", "2": "Two"}
