"""V2-014 (RequestRequire.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
    - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): min_length, max_length, giới hạn số thẻ tối thiểu, giới hạn số thẻ tối đa
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [self] → visibility của field, field có trong form, count_length_in, field 'tags', original_help_text của tags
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

@pytest.mark.django_db
def test_U061_BB_01():
    event = _cfp(
        EventFactory(),
        abstract={"visibility": "required", "min_length": 10, "max_length": 100},
        tags=(1, 3),
    )
    form = _make_rr_form(event)
    f = form.fields["abstract"]
    assert f.required is True and f.widget.is_required is True
    assert f.widget.attrs["data-minlength"] == 10
    assert f.widget.attrs["data-maxlength"] == 100
    assert f.widget.attrs["data-count-in"] == "chars"
    assert _has_partial(f, "validate_field_length")
    assert "Please write between 10 and 100 characters." in f.help_text
    tags = form.fields["tags"]
    assert _has_partial(tags, "validate_tag_count")
    assert tags.help_text.endswith("Please select between 1 and 3 tags.")
    assert tags.help_text == tags.help_text.strip()

@pytest.mark.django_db
def test_U061_BB_02():
    event = _cfp(
        EventFactory(),
        abstract={"visibility": "optional", "min_length": 5, "max_length": None},
        tags=(None, None),
        count_in="words",
    )
    form = _make_rr_form(event, tags_help="Pick tags")
    f = form.fields["abstract"]
    assert f.required is False
    assert f.widget.attrs["data-minlength"] == 5
    assert f.widget.attrs["data-count-in"] == "words"
    assert "data-maxlength" not in f.widget.attrs
    assert "Please write at least 5 words." in f.help_text
    tags = form.fields["tags"]
    assert tags.help_text == "Pick tags"
    assert not _has_partial(tags, "validate_tag_count")

@pytest.mark.django_db
def test_U061_BB_03():
    event = _cfp(
        EventFactory(),
        abstract={"visibility": "required", "min_length": None, "max_length": 50},
        tags=(None, None),
    )
    form = _make_rr_form(event, tags_help="")
    f = form.fields["abstract"]
    assert f.widget.attrs["data-maxlength"] == 50
    assert "data-minlength" not in f.widget.attrs
    assert "Please write at most 50 characters." in f.help_text
    tags = form.fields["tags"]
    assert not _has_partial(tags, "validate_tag_count")
    assert tags.help_text == ""

@pytest.mark.django_db
def test_U061_BB_04():
    event = _cfp(
        EventFactory(),
        abstract={"visibility": "optional", "min_length": None, "max_length": None},
    )
    form = _make_rr_form(event, with_tags=False)
    f = form.fields["abstract"]
    assert not any(k.startswith("data-") for k in f.widget.attrs)
    assert not _has_partial(f, "validate_field_length")
    assert f.help_text == ""
    assert "tags" not in form.fields

@pytest.mark.django_db
def test_U061_BB_05():
    event = _cfp(EventFactory(), abstract={"visibility": "do_not_ask"})
    form = _make_rr_form(event)
    assert "abstract" not in form.fields

@pytest.mark.django_db
def test_U061_BB_06():
    event = _cfp(EventFactory(), notes={"visibility": "required"})
    form = _make_rr_form(event, extra_keys=("notes",))
    assert "notes" not in form.fields
    assert "abstract" in form.fields

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.django_db
def test_U061_BB_07():
    event = _cfp(
        EventFactory(),
        abstract={"visibility": "required", "min_length": 0, "max_length": 0},
    )
    form = _make_rr_form(event)
    f = form.fields["abstract"]
    assert not any(k.startswith("data-") for k in f.widget.attrs)
    assert not _has_partial(f, "validate_field_length")

@pytest.mark.django_db
def test_U061_BB_08():
    event = _cfp(
        EventFactory(),
        abstract={"visibility": "required", "min_length": 1, "max_length": None},
    )
    form = _make_rr_form(event)
    f = form.fields["abstract"]
    assert f.widget.attrs["data-minlength"] == 1
    assert f.widget.attrs["data-count-in"] == "chars"
    assert "Please write at least 1 characters." in f.help_text

@pytest.mark.django_db
def test_U061_BB_09():
    event = _cfp(
        EventFactory(),
        abstract={"visibility": "required", "min_length": None, "max_length": 1},
    )
    form = _make_rr_form(event)
    f = form.fields["abstract"]
    assert f.widget.attrs["data-maxlength"] == 1
    assert "data-minlength" not in f.widget.attrs
    assert f.widget.attrs["data-count-in"] == "chars"
    assert "Please write at most 1 characters." in f.help_text

@pytest.mark.django_db
def test_U061_BB_10():
    event = _cfp(
        EventFactory(),
        abstract={"visibility": "required", "min_length": 10, "max_length": 100},
        tags=(0, 0),
    )
    form = _make_rr_form(event, tags_help="Pick tags")
    tags = form.fields["tags"]
    assert not _has_partial(tags, "validate_tag_count")
    assert tags.help_text == "Pick tags"

@pytest.mark.django_db
def test_U061_BB_11():
    event = _cfp(
        EventFactory(),
        abstract={"visibility": "required", "min_length": 10, "max_length": 100},
        tags=(1, None),
    )
    form = _make_rr_form(event, tags_help="")
    tags = form.fields["tags"]
    assert _has_partial(tags, "validate_tag_count")
    assert "Please select at least 1 tags." in tags.help_text

@pytest.mark.django_db
def test_U061_BB_12():
    event = _cfp(
        EventFactory(),
        abstract={"visibility": "required", "min_length": 10, "max_length": 100},
        tags=(None, 1),
    )
    form = _make_rr_form(event, tags_help="")
    tags = form.fields["tags"]
    assert _has_partial(tags, "validate_tag_count")
    assert "Please select at most 1 tags." in tags.help_text
