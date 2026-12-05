"""V2-226 (RequestRequire.get_help_text) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: min_length, max_length, text, count_in (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U182 (RequestRequire.get_help_text) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('args, expected', [(('Hi', None, None, 'chars'), 'Hi'), (('Intro', 10, 20, 'chars'), 'Intro Please write between 10 and 20 characters.'), (('', None, 50, 'words'), 'Please write at most 50 words.')], ids=['U182-BB-01', 'U182-BB-02', 'U182-BB-03'])
def test_get_help_text(args, expected):
    assert RequestRequire.get_help_text(*args) == expected


@pytest.mark.xfail(reason="NGHI LỖI: ném KeyError 'minmaxlines' do tra dict trực tiếp", strict=True)
def test_U182_BB_04():
    with pytest.raises(ValueError):
        RequestRequire.get_help_text("", 1, 2, "lines")
