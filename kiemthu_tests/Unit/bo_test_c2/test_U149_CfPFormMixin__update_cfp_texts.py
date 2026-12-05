# U149 (CfPFormMixin._update_cfp_texts) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django import forms
from pretalx.cfp.forms import CfPFormMixin, RequestRequire


pytestmark = pytest.mark.unit

class _DummyCfPForm(CfPFormMixin, forms.Form):
    title = forms.CharField(label="Default Title", help_text="Default Help")
    notes = forms.CharField(label="Default Notes", help_text="Default Notes Help")

class _DummyRequestRequireForm(RequestRequire, forms.Form):
    title = forms.CharField(required=False)
    abstract = forms.CharField(required=False)
    notes = forms.CharField(required=False)
    tags = forms.CharField(required=False, help_text="Existing tag help")

    class Meta:
        request_require = ("title", "abstract", "notes", "do_not_record")

    def __init__(self, *args, event=None, **kwargs):
        self.event = event
        super().__init__(*args, **kwargs)

def _make_event(*, fields_config, count_in="chars", tag_limits=(None, None)):
    return SimpleNamespace(
        cfp=SimpleNamespace(
            settings={"count_length_in": count_in},
            fields=fields_config,
            tag_limits=tag_limits,
        )
    )


def test_cfp_form_mixin_update_cfp_texts_early_returns_and_updates():
    form = _DummyCfPForm(
        field_configuration=[
            {"key": "title", "help_text": "Custom **help**", "label": "Custom Title"},
            {"key": "notes", "help_text": "", "label": ""},
        ]
    )

    assert form.fields["title"].label == "Custom Title"
    assert "Custom" in str(form.fields["title"].help_text)
    assert form.fields["notes"].label == "Default Notes"
    assert form.fields["notes"].help_text == "Default Notes Help"

    # Unknown field_name and empty field_configuration return early without error
    form._update_cfp_texts("nonexistent")
    form.field_configuration = None
    form._update_cfp_texts("title")
    assert form.fields["title"].label == "Custom Title"
