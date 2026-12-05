# U183 (RequestRequire.validate_tag_count) — Bộ test Hộp trắng (C2)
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


def test_request_require_validate_tag_count_accepts_and_rejects():
    RequestRequire.validate_tag_count(["a", "b"], 1, 3)

    with pytest.raises(forms.ValidationError, match="You selected 0 tags."):
        RequestRequire.validate_tag_count([], 1, 3)

    with pytest.raises(forms.ValidationError, match="You selected 4 tags."):
        RequestRequire.validate_tag_count(["a", "b", "c", "d"], 1, 3)
