# V2-268 (form_field_choices) — Bộ test Phân hoạch
from django import forms
import pytest
from pretalx.common.templatetags.history import form_field_choices


pytestmark = pytest.mark.unit


def test_V2_268_BB_01():
    field = forms.ChoiceField(choices=[("a", "Alpha"), ("b", "Beta")])
    assert form_field_choices(field) == {"a": "Alpha", "b": "Beta"}


def test_V2_268_BB_02():
    field = forms.MultipleChoiceField(choices=[("x", "X")])
    assert form_field_choices(field) == {"x": "X"}


def test_V2_268_BB_03():
    field = forms.ModelChoiceField(queryset=None)
    assert form_field_choices(field) == {}


def test_V2_268_BB_04():
    assert form_field_choices(forms.CharField()) == {}


def test_V2_268_BB_05():
    assert form_field_choices(None) == {}
