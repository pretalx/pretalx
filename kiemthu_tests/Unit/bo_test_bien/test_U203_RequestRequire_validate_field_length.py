# U203 (RequestRequire.validate_field_length) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('value, min_len, max_len, count_in', [('a' * 10, 10, 20, 'chars'), ('a' * 20, 10, 20, 'chars'), ('a' * 11, 10, 20, 'chars'), ('a' * 19, 10, 20, 'chars')], ids=['U203-BB-08', 'U203-BB-09', 'U203-BB-11', 'U203-BB-12'])
def test_validate_field_length_ok(value, min_len, max_len, count_in):
    assert RequestRequire.validate_field_length(value, min_len, max_len, count_in) is None


@pytest.mark.parametrize('value, min_len, max_len, count_in, message', [('a' * 9, 10, 20, 'chars', 'Please write between 10 and 20 characters. You wrote 9 characters.'), ('a' * 21, 10, 20, 'chars', 'Please write between 10 and 20 characters. You wrote 21 characters.')], ids=['U203-BB-10', 'U203-BB-13'])
def test_validate_field_length_error(value, min_len, max_len, count_in, message):
    with pytest.raises(forms.ValidationError) as exc:
        RequestRequire.validate_field_length(value, min_len, max_len, count_in)
    assert exc.value.messages == [message]
