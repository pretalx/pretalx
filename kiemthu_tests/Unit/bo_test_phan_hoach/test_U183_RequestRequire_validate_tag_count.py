# U183 (RequestRequire.validate_tag_count) — Bộ test Phân hoạch
from functools import partial
import pytest
from django import forms
from pretalx.cfp.forms import CfPFormMixin, RequestRequire
from pretalx.common.templatetags.rich_text import rich_text
from tests.factories import EventFactory


class _CfpForm(CfPFormMixin, forms.Form):
    title = forms.CharField(label="Orig", help_text="OrigHelp")

class _NoTitleForm(CfPFormMixin, forms.Form):
    abstract = forms.CharField()

def _make_rr_form(event, with_tags=True, tags_help="", extra_keys=()):
    class _RRForm(RequestRequire, forms.Form):
        abstract = forms.CharField(required=False, help_text="")
        if with_tags:
            tags = forms.MultipleChoiceField(
                choices=[("a", "a")], required=False, help_text=tags_help
            )

        class Meta:
            request_require = ["abstract", *extra_keys]

        def __init__(self, *args, **kwargs):
            self.event = event
            super().__init__(*args, **kwargs)

    return _RRForm()

def _cfp(event, abstract=None, tags=None, count_in="chars", **extra):
    fields = event.cfp.fields
    if abstract is not None:
        fields["abstract"] = abstract
    if tags is not None:
        fields["tags"] = {"visibility": "optional", "min": tags[0], "max": tags[1]}
    fields.update(extra)
    event.cfp.settings["count_length_in"] = count_in
    event.cfp.save()
    return event

def _has_partial(field, func_name):
    return any(
        isinstance(v, partial) and v.func.__name__ == func_name for v in field.validators
    )


@pytest.mark.parametrize('count, min_n, max_n', [(3, 2, 4), (2, 1, None), (1, None, 3), (2, 2, 2)], ids=['U183-BB-01', 'U183-BB-02', 'U183-BB-03', 'U183-BB-04'])
def test_validate_tag_count_ok(count, min_n, max_n):
    value = [f"t{i}" for i in range(count)]
    assert RequestRequire.validate_tag_count(value, min_n, max_n) is None


@pytest.mark.parametrize('value, min_n, max_n, message', [(['t1'], 2, 2, 'Please select exactly 2 tags. You selected 1 tags.'), (None, 1, None, 'Please select at least 1 tags. You selected 0 tags.'), (['t1', 't2', 't3', 't4'], None, 3, 'Please select at most 3 tags. You selected 4 tags.')], ids=['U183-BB-05', 'U183-BB-06', 'U183-BB-07'])
def test_validate_tag_count_error(value, min_n, max_n, message):
    with pytest.raises(forms.ValidationError) as exc:
        RequestRequire.validate_tag_count(value, min_n, max_n)
    assert exc.value.messages == [message]
