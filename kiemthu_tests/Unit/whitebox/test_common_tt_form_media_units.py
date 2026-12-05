from types import SimpleNamespace

import pytest
from django import forms
from django.template import Context

from pretalx.common.templatetags.form_media import (
    DEFAULT_FORM_MEDIA,
    DEFAULT_FORMSET_MEDIA,
    DEFAULT_TABLE_MEDIA,
    FILTER_MEDIA,
    form_media,
)

pytestmark = pytest.mark.unit


class _SampleForm(forms.Form):
    name = forms.CharField()

    class Media:
        js = ("sample/form.js",)


class _OtherForm(forms.Form):
    title = forms.CharField()

    class Media:
        js = ("other/form.js",)


class _BrokenEmptyFormSet(forms.BaseFormSet):
    form = _SampleForm
    extra = 0
    max_num = 0
    min_num = 0
    validate_max = False
    validate_min = False
    can_order = False
    can_delete = False
    absolute_max = 1000
    renderer = None

    def __iter__(self):
        return iter(())

    @property
    def empty_form(self):
        raise RuntimeError("no empty form")


def test_form_media_is_noop_when_already_rendered():
    context = Context({"__form_media_only_once": True})

    assert form_media(context, always_base=True) == ""


def test_form_media_empty_context_returns_empty_media_unless_always_base():
    empty_ctx = Context({"plain": "value", "empty_list": []})
    result = form_media(empty_ctx)
    assert isinstance(result, forms.Media)
    assert result._js == []
    assert result._css == {}

    base_ctx = Context({})
    base_result = form_media(base_ctx, always_base=True)
    assert base_result._js == DEFAULT_FORM_MEDIA._js


def test_form_media_collects_formsets_forms_media_and_lists():
    SampleFormSet = forms.formset_factory(_SampleForm, extra=1)
    EmptyFormSet = forms.formset_factory(_SampleForm, extra=0)
    direct_media = forms.Media(css={"all": ["direct.css"]})

    context = Context(
        {
            "non_empty_formset": SampleFormSet(),
            "empty_formset": EmptyFormSet(),
            "broken_formset": _BrokenEmptyFormSet(prefix="broken"),
            "single_form": _SampleForm(),
            "direct_media": direct_media,
            "extra_forms": [_SampleForm(), "not-a-form", _OtherForm()],
            "other_forms": [_OtherForm()],
            "non_form_list": ["not-a-form"],
        }
    )

    result = form_media(context)

    js_paths = [str(item) for item in result._js]
    assert str(DEFAULT_FORM_MEDIA._js[0]) in js_paths
    assert str(DEFAULT_FORMSET_MEDIA._js[0]) in js_paths
    assert any("sample/form.js" in path for path in js_paths)
    assert any("other/form.js" in path for path in js_paths)
    assert "direct.css" in result._css["all"]


def test_form_media_table_media_with_filterset_config_export_and_extras():
    config_form = _SampleForm()
    export_form = _OtherForm()
    export_form.columns_form = SimpleNamespace(
        media=forms.Media(js=["columns.js"])
    )
    table = SimpleNamespace(
        filterset=object(),
        configuration_form=config_form,
        exportable=True,
        export_form=export_form,
    )
    context = Context({"table": table})

    result = form_media(
        context,
        table_media=True,
        extra_js="extra1.js,extra2.js",
        extra_css="extra1.css,extra2.css",
    )

    js_paths = [str(item) for item in result._js]
    css_paths = result._css["all"]
    assert str(FILTER_MEDIA._js[0]) in js_paths
    assert str(DEFAULT_TABLE_MEDIA._js[0]) in js_paths
    assert any("sample/form.js" in path for path in js_paths)
    assert any("other/form.js" in path for path in js_paths)
    assert any("columns.js" in path for path in js_paths)
    assert any("extra1.js" in path for path in js_paths)
    assert any("extra2.js" in path for path in js_paths)
    assert "extra1.css" in css_paths
    assert "extra2.css" in css_paths


def test_form_media_table_media_without_table_or_optional_features():
    ctx_no_table = Context({})
    res_no_table = form_media(ctx_no_table, table_media=True)
    assert res_no_table._js == []

    plain_table = SimpleNamespace(filterset=None, configuration_form=None, exportable=False)
    ctx_plain = Context({"table": plain_table})
    res_plain = form_media(ctx_plain, table_media=True)
    assert str(DEFAULT_TABLE_MEDIA._js[0]) in [str(j) for j in res_plain._js]
    assert str(FILTER_MEDIA._js[0]) not in [str(j) for j in res_plain._js]
