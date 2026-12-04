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


def test_U119_BB_01():
    FS = forms.formset_factory(ErrForm, formset=BadFormSet, extra=0, min_num=1)
    fs = FS(data={"form-TOTAL_FORMS": "1", "form-INITIAL_FORMS": "0", "form-0-title": ""})
    fs.is_valid()
    result = form_errors(fs, fields=False)
    assert result["errors"] == ["Too many", "X"]
    assert result["field_errors"] == []
    assert fs.error_summary_rendered is True
    assert fs.forms[0].error_summary_rendered is True


def test_U119_BB_02():
    assert form_errors(None) == EMPTY


def test_U119_BB_03():
    form = _msg_form("a")
    form_errors(form)
    assert form_errors(form) == EMPTY


def test_U119_BB_04():
    assert form_errors() == EMPTY


def test_U119_BB_05():
    form = HiddenForm(data={"title": "", "h": "v"})
    form.is_valid()
    result = form_errors(form)
    assert result["errors"] == ["Bad", "H"]
    assert [f.name for f in result["field_errors"]] == ["title"]
    assert form.error_summary_rendered is True


def test_U119_BB_06():
    assert form_errors(_msg_form("a"), None, _msg_form("b"))["errors"] == ["a", "b"]
