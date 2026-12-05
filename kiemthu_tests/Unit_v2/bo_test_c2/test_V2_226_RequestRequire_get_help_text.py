# U182 (RequestRequire.get_help_text) — Bộ test Hộp trắng (C2)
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
    ("text", "min_length", "max_length", "count_in", "expected"),
    (
        ("Base", None, None, "chars", "Base"),
        ("", 5, 10, "chars", "Please write between 5 and 10 characters."),
        ("Intro:", 5, 10, "words", "Intro: Please write between 5 and 10 words."),
        ("", 5, None, "chars", "Please write at least 5 characters."),
        ("", None, 10, "words", "Please write at most 10 words."),
    ),
)
def test_request_require_get_help_text(
    text, min_length, max_length, count_in, expected
):
    assert RequestRequire.get_help_text(text, min_length, max_length, count_in) == expected
