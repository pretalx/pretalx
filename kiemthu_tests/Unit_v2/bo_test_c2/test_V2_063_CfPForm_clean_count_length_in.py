# V2-063 (CfPForm.clean_count_length_in) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django import forms

from pretalx.orga.forms import cfp as cfp_mod
from pretalx.orga.forms.cfp import CfPForm

pytestmark = pytest.mark.unit


def _make_form(count_length_in, fields):
    return SimpleNamespace(
        cleaned_data={"count_length_in": count_length_in},
        instance=SimpleNamespace(fields=fields),
    )


def test_c2_non_chars_returns_immediately():
    # L105->L106 (T)
    form = _make_form("words", {"title": {"max_length": 999}})
    assert CfPForm.clean_count_length_in(form) == "words"


def test_c2_chars_empty_fields_zero_iterations():
    # L105->L109 (F), L109->L128 (0 iterations)
    form = _make_form("chars", {})
    assert CfPForm.clean_count_length_in(form) == "chars"


def test_c2_chars_multiple_fields_skip_and_valid(monkeypatch):
    # L109 loop (3x) + exit, L110 (T & F), L113 (T & F), L116->L109 (F)
    field_map = {
        "abstract": SimpleNamespace(max_length=None, verbose_name="Abstract"),
        "title": SimpleNamespace(max_length=200, verbose_name="Title"),
    }
    monkeypatch.setattr(cfp_mod, "get_length_field", lambda key: field_map[key])
    form = _make_form(
        "chars",
        {
            "not_configurable": {"max_length": 999},
            "abstract": {"max_length": 999},
            "title": {"min_length": None, "max_length": 200},
        },
    )
    assert CfPForm.clean_count_length_in(form) == "chars"


def test_c2_chars_length_exceeds_raises_validation_error(monkeypatch):
    # L116->L117 (T)
    monkeypatch.setattr(
        cfp_mod,
        "get_length_field",
        lambda key: SimpleNamespace(max_length=200, verbose_name="Title"),
    )
    form = _make_form("chars", {"title": {"min_length": 0, "max_length": 201}})
    with pytest.raises(forms.ValidationError):
        CfPForm.clean_count_length_in(form)
