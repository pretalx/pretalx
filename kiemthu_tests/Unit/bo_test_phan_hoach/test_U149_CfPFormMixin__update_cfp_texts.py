# U149 (CfPFormMixin._update_cfp_texts) — Bộ test Phân hoạch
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


def test_U149_BB_01():
    form = _CfpForm()
    form.field_configuration = {"title": {"help_text": "Short", "label": "Name"}}
    form.fields["title"].added_help_text = "Max 5 words"
    form._update_cfp_texts("title")
    field = form.fields["title"]
    assert field.original_help_text == "Short"
    assert field.help_text == rich_text("Short Max 5 words")
    assert field.label == "Name"


def test_U149_BB_02():
    form = _CfpForm()
    form.field_configuration = {"title": {}}
    form._update_cfp_texts("title")
    field = form.fields["title"]
    assert field.original_help_text == ""
    assert (field.help_text, field.label) == ("OrigHelp", "Orig")


def test_U149_BB_03():
    form = _NoTitleForm()
    form.field_configuration = {"title": {"help_text": "X", "label": "Y"}}
    form._update_cfp_texts("title")
    assert "title" not in form.fields
    assert not hasattr(form.fields["abstract"], "original_help_text")


def test_U149_BB_04():
    form = _CfpForm(field_configuration=None)
    form._update_cfp_texts("title")
    field = form.fields["title"]
    assert (field.help_text, field.label) == ("OrigHelp", "Orig")
    assert not hasattr(field, "original_help_text")
