# V2-268 (form_field_choices) — Bộ test Biên & Cận biên
from django import forms
import pytest
from pretalx.common.templatetags.history import form_field_choices


pytestmark = pytest.mark.unit


def test_V2_268_BB_06():
    assert form_field_choices(forms.ChoiceField(choices=[])) == {}


def test_V2_268_BB_07():
    assert form_field_choices(forms.ChoiceField(choices=[("k", "Val")])) == {"k": "Val"}
