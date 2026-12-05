# U119 (form_errors) — Bộ test Biên & Cận biên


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


def test_U119_BB_05():
    form = HiddenForm(data={"title": "", "h": "v"})
    form.is_valid()
    result = form_errors(form)
    assert result["errors"] == ["Bad", "H"]
    assert [f.name for f in result["field_errors"]] == ["title"]
    assert form.error_summary_rendered is True


def test_U119_BB_06():
    assert form_errors(_msg_form("a"), None, _msg_form("b"))["errors"] == ["a", "b"]
