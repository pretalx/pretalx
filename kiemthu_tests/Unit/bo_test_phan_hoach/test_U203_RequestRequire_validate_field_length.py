# U203 (RequestRequire.validate_field_length) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('value, min_len, max_len, count_in', [('  ' + 'a' * 15 + '  ', 10, 20, 'chars'), ('one two\r\nthree four', 4, None, 'words'), ('a\r\nb', None, 20, 'chars')], ids=['U203-BB-01', 'U203-BB-02', 'U203-BB-03'])
def test_validate_field_length_ok(value, min_len, max_len, count_in):
    assert RequestRequire.validate_field_length(value, min_len, max_len, count_in) is None


@pytest.mark.parametrize('value, min_len, max_len, count_in, message', [('  abc  ', 4, None, 'chars', 'Please write at least 4 characters. You wrote 3 characters.'), ('one two three', None, 2, 'words', 'Please write at most 2 words. You wrote 3 words.'), (None, 1, None, 'chars', 'Please write at least 1 characters. You wrote 0 characters.')], ids=['U203-BB-04', 'U203-BB-05', 'U203-BB-07'])
def test_validate_field_length_error(value, min_len, max_len, count_in, message):
    with pytest.raises(forms.ValidationError) as exc:
        RequestRequire.validate_field_length(value, min_len, max_len, count_in)
    assert exc.value.messages == [message]


@pytest.mark.xfail(reason="NGHI LỖI: KeyError khi tra texts/errors với count_in lạ", strict=True)
def test_U203_BB_06():
    with pytest.raises(forms.ValidationError):
        RequestRequire.validate_field_length("abc", 5, None, "lines")
