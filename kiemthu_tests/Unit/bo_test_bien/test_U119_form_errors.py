# U119 (form_errors) — Bộ test Biên
from django import forms
from pretalx.common.templatetags.form_errors import form_errors


class ErrForm(forms.Form):
    title = forms.CharField()

    def clean(self):
        raise forms.ValidationError("X")

class BadFormSet(forms.BaseFormSet):
    def clean(self):
        raise forms.ValidationError("Too many")

class HiddenForm(forms.Form):
    title = forms.CharField()
    h = forms.CharField(widget=forms.HiddenInput)

    def clean_h(self):
        raise forms.ValidationError("H")

    def clean(self):
        raise forms.ValidationError("Bad")

def _msg_form(msg):
    class F(forms.Form):
        def clean(self):
            raise forms.ValidationError(msg)

    form = F(data={})
    form.is_valid()
    return form

EMPTY = {"errors": [], "field_errors": []}


def test_U119_BB_04():
    assert form_errors() == EMPTY
