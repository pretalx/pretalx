# U203 (RequestRequire.validate_field_length) — Bộ test Hộp trắng (C2)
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


@pytest.mark.parametrize(
    ("value", "min_length", "max_length", "count_in"),
    (
        ("hello", 3, 10, "chars"),
        ("one two three", 2, 4, "words"),
    ),
)
def test_request_require_validate_field_length_accepts_valid_values(
    value, min_length, max_length, count_in
):
    RequestRequire.validate_field_length(value, min_length, max_length, count_in)


@pytest.mark.parametrize(
    ("value", "min_length", "max_length", "count_in", "expected_fragment"),
    (
        ("hi", 5, 10, "chars", "You wrote 2 characters."),
        ("too many characters here", 5, 10, "chars", "You wrote 24 characters."),
        ("one", 2, 4, "words", "You wrote 1 words."),
        ("one two three four five", 2, 4, "words", "You wrote 5 words."),
    ),
)
def test_request_require_validate_field_length_rejects_out_of_bounds(
    value, min_length, max_length, count_in, expected_fragment
):
    with pytest.raises(forms.ValidationError) as exc_info:
        RequestRequire.validate_field_length(value, min_length, max_length, count_in)
    assert expected_fragment in str(exc_info.value)
