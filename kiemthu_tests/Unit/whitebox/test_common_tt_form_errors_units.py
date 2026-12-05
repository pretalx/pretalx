from types import SimpleNamespace

import pytest

from pretalx.common.templatetags.form_errors import form_errors

pytestmark = pytest.mark.unit


def _make_form(*, non_field=(), hidden=(), visible=(), rendered=False):
    form = SimpleNamespace(
        non_field_errors=lambda: non_field,
        hidden_fields=lambda: hidden,
        visible_fields=lambda: visible,
    )
    if rendered:
        form.error_summary_rendered = True
    return form


class _DummyFormSet:
    def __init__(self, non_form_errors):
        self._non_form_errors = non_form_errors

    def non_form_errors(self):
        return self._non_form_errors

    def __iter__(self):
        return iter(())


def test_form_errors_collects_form_formset_hidden_and_visible_errors():
    hidden_err = SimpleNamespace(errors=["hidden error"])
    visible_err = SimpleNamespace(errors=["visible error"])
    visible_ok = SimpleNamespace(errors=[])
    regular_form = _make_form(
        non_field=["form error"],
        hidden=[hidden_err],
        visible=[visible_err, visible_ok],
    )
    formset = _DummyFormSet(["formset error"])
    already_rendered = _make_form(non_field=["ignored"], rendered=True)

    result = form_errors(regular_form, formset, already_rendered)

    assert result["errors"] == ["form error", "hidden error", "formset error"]
    assert result["field_errors"] == [visible_err]
    assert regular_form.error_summary_rendered is True
    assert formset.error_summary_rendered is True


def test_form_errors_skips_field_errors_when_fields_false():
    visible_err = SimpleNamespace(errors=["visible error"])
    form = _make_form(non_field=["form error"], visible=[visible_err])

    result = form_errors(form, fields=False)

    assert result == {"errors": ["form error"], "field_errors": []}
