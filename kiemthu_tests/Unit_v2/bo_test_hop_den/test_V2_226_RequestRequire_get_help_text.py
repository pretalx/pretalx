"""V2-226 (RequestRequire.get_help_text) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): min_length, max_length
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): text, count_in
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from functools import partial
import pytest
from django import forms
from pretalx.cfp.forms import CfPFormMixin, RequestRequire
from pretalx.common.templatetags.rich_text import rich_text
from tests.factories import EventFactory

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize(
    "args, expected",
    [
        (("", 0, 0), ""),
        (("", 1, None, "chars"), "Please write at least 1 characters."),
        (("", None, 1, "chars"), "Please write at most 1 characters."),
        (("", 2, None, "chars"), "Please write at least 2 characters."),
        (("", None, 2, "chars"), "Please write at most 2 characters."),
    ],
    ids=["U182-BB-05", "U182-BB-06", "U182-BB-07", "U182-BB-08", "U182-BB-09"],
)
def test_get_help_text_bva(args, expected):
    assert RequestRequire.get_help_text(*args) == expected
