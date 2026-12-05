# U183 (RequestRequire.validate_tag_count) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('count, min_n, max_n', [(2, 2, 4), (4, 2, 4)], ids=['U183-BB-08', 'U183-BB-09'])
def test_validate_tag_count_ok(count, min_n, max_n):
    value = [f"t{i}" for i in range(count)]
    assert RequestRequire.validate_tag_count(value, min_n, max_n) is None


@pytest.mark.parametrize('value, min_n, max_n, message', [(['t1'], 2, 4, 'Please select between 2 and 4 tags. You selected 1 tags.'), ([f't{i}' for i in range(5)], 2, 4, 'Please select between 2 and 4 tags. You selected 5 tags.')], ids=['U183-BB-10', 'U183-BB-11'])
def test_validate_tag_count_error(value, min_n, max_n, message):
    with pytest.raises(forms.ValidationError) as exc:
        RequestRequire.validate_tag_count(value, min_n, max_n)
    assert exc.value.messages == [message]
