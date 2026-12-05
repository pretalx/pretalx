# U061 (RequestRequire.__init__) — Bộ test Hộp trắng (C2)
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


def test_request_require_init_configures_visibility_lengths_and_tags():
    event = _make_event(
        fields_config={
            "title": {"visibility": "required", "min_length": 5, "max_length": 50},
            "abstract": {"visibility": "optional", "min_length": 10},
            "notes": {"visibility": "do_not_ask"},
            "do_not_record": {"visibility": "optional"},
        },
        count_in="words",
        tag_limits=(1, 3),
    )

    form = _DummyRequestRequireForm(event=event)

    assert "notes" not in form.fields
    assert form.fields["title"].required is True
    assert form.fields["title"].widget.is_required is True
    assert form.fields["title"].widget.attrs["data-minlength"] == 5
    assert form.fields["title"].widget.attrs["data-maxlength"] == 50
    assert form.fields["title"].widget.attrs["data-count-in"] == "words"
    assert "5 and 50 words" in str(form.fields["title"].help_text)

    assert form.fields["abstract"].required is False
    assert "data-maxlength" not in form.fields["abstract"].widget.attrs
    assert "at least 10 words" in str(form.fields["abstract"].help_text)

    assert "Existing tag help" in str(form.fields["tags"].help_text)
    assert "between 1 and 3 tags" in str(form.fields["tags"].help_text)


def test_request_require_init_handles_max_only_no_limits_and_no_tags_field():
    class _NoTagsForm(RequestRequire, forms.Form):
        abstract = forms.CharField(required=False)

        class Meta:
            request_require = ("abstract",)

        def __init__(self, *args, event=None, **kwargs):
            self.event = event
            super().__init__(*args, **kwargs)

    event_max_only = _make_event(
        fields_config={"abstract": {"visibility": "optional", "max_length": 100}},
        tag_limits=(None, None),
    )
    form_no_tags = _NoTagsForm(event=event_max_only)
    assert "data-minlength" not in form_no_tags.fields["abstract"].widget.attrs
    assert form_no_tags.fields["abstract"].widget.attrs["data-maxlength"] == 100

    event_no_limits = _make_event(
        fields_config={
            "title": {"visibility": "optional"},
            "abstract": {"visibility": "optional"},
            "notes": {"visibility": "optional"},
        },
        tag_limits=(None, None),
    )
    form_with_tags = _DummyRequestRequireForm(event=event_no_limits)
    assert form_with_tags.fields["tags"].help_text == "Existing tag help"

    # Tags field with neither tag_limits nor original_help_text
    class _EmptyTagsForm(RequestRequire, forms.Form):
        tags = forms.CharField(required=False)

        class Meta:
            request_require = ()

        def __init__(self, *args, event=None, **kwargs):
            self.event = event
            super().__init__(*args, **kwargs)

    form_empty_tags = _EmptyTagsForm(event=event_no_limits)
    assert form_empty_tags.fields["tags"].help_text == ""
