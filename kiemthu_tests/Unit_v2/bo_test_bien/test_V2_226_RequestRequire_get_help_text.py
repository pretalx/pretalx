"""V2-226 (RequestRequire.get_help_text) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: min_length, max_length (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U182 (RequestRequire.get_help_text) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('args, expected', [(('', 0, 0), ''), (('', 1, None, 'chars'), 'Please write at least 1 characters.'), (('', None, 1, 'chars'), 'Please write at most 1 characters.')], ids=['U182-BB-05', 'U182-BB-06', 'U182-BB-07'])
def test_get_help_text(args, expected):
    assert RequestRequire.get_help_text(*args) == expected
