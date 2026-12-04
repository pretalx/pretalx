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


# ---------- CfPFormMixin._update_cfp_texts (U149) ----------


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


# ---------- RequestRequire.__init__ (U061) ----------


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


# ---------- RequestRequire.get_help_text (U182) ----------


@pytest.mark.parametrize(
    "args, expected",
    [
        (("Hi", None, None, "chars"), "Hi"),
        (("Intro", 10, 20, "chars"), "Intro Please write between 10 and 20 characters."),
        (("", None, 50, "words"), "Please write at most 50 words."),
        (("", 0, 0), ""),
        (("", 1, None, "chars"), "Please write at least 1 characters."),
        (("", None, 1, "chars"), "Please write at most 1 characters."),
    ],
    ids=["U182-BB-01", "U182-BB-02", "U182-BB-03", "U182-BB-05", "U182-BB-06", "U182-BB-07"],
)
def test_get_help_text(args, expected):
    assert RequestRequire.get_help_text(*args) == expected


@pytest.mark.xfail(reason="NGHI LỖI: ném KeyError 'minmaxlines' do tra dict trực tiếp", strict=True)
def test_U182_BB_04():
    with pytest.raises(ValueError):
        RequestRequire.get_help_text("", 1, 2, "lines")


# ---------- RequestRequire.validate_field_length (U203) ----------


@pytest.mark.parametrize(
    "value, min_len, max_len, count_in",
    [
        ("  " + "a" * 15 + "  ", 10, 20, "chars"),
        ("one two\r\nthree four", 4, None, "words"),
        ("a\r\nb", None, 20, "chars"),
        ("a" * 10, 10, 20, "chars"),
        ("a" * 20, 10, 20, "chars"),
        ("a" * 11, 10, 20, "chars"),
        ("a" * 19, 10, 20, "chars"),
    ],
    ids=["U203-BB-01", "U203-BB-02", "U203-BB-03", "U203-BB-08", "U203-BB-09", "U203-BB-11", "U203-BB-12"],
)
def test_validate_field_length_ok(value, min_len, max_len, count_in):
    assert RequestRequire.validate_field_length(value, min_len, max_len, count_in) is None


@pytest.mark.parametrize(
    "value, min_len, max_len, count_in, message",
    [
        ("  abc  ", 4, None, "chars", "Please write at least 4 characters. You wrote 3 characters."),
        ("one two three", None, 2, "words", "Please write at most 2 words. You wrote 3 words."),
        (None, 1, None, "chars", "Please write at least 1 characters. You wrote 0 characters."),
        ("a" * 9, 10, 20, "chars", "Please write between 10 and 20 characters. You wrote 9 characters."),
        ("a" * 21, 10, 20, "chars", "Please write between 10 and 20 characters. You wrote 21 characters."),
    ],
    ids=["U203-BB-04", "U203-BB-05", "U203-BB-07", "U203-BB-10", "U203-BB-13"],
)
def test_validate_field_length_error(value, min_len, max_len, count_in, message):
    with pytest.raises(forms.ValidationError) as exc:
        RequestRequire.validate_field_length(value, min_len, max_len, count_in)
    assert exc.value.messages == [message]


@pytest.mark.xfail(reason="NGHI LỖI: KeyError khi tra texts/errors với count_in lạ", strict=True)
def test_U203_BB_06():
    with pytest.raises(forms.ValidationError):
        RequestRequire.validate_field_length("abc", 5, None, "lines")


# ---------- RequestRequire.validate_tag_count (U183) ----------


@pytest.mark.parametrize(
    "count, min_n, max_n",
    [(3, 2, 4), (2, 1, None), (1, None, 3), (2, 2, 2), (2, 2, 4), (4, 2, 4)],
    ids=["U183-BB-01", "U183-BB-02", "U183-BB-03", "U183-BB-04", "U183-BB-08", "U183-BB-09"],
)
def test_validate_tag_count_ok(count, min_n, max_n):
    value = [f"t{i}" for i in range(count)]
    assert RequestRequire.validate_tag_count(value, min_n, max_n) is None


@pytest.mark.parametrize(
    "value, min_n, max_n, message",
    [
        (["t1"], 2, 2, "Please select exactly 2 tags. You selected 1 tags."),
        (None, 1, None, "Please select at least 1 tags. You selected 0 tags."),
        (["t1", "t2", "t3", "t4"], None, 3, "Please select at most 3 tags. You selected 4 tags."),
        (["t1"], 2, 4, "Please select between 2 and 4 tags. You selected 1 tags."),
        ([f"t{i}" for i in range(5)], 2, 4, "Please select between 2 and 4 tags. You selected 5 tags."),
    ],
    ids=["U183-BB-05", "U183-BB-06", "U183-BB-07", "U183-BB-10", "U183-BB-11"],
)
def test_validate_tag_count_error(value, min_n, max_n, message):
    with pytest.raises(forms.ValidationError) as exc:
        RequestRequire.validate_tag_count(value, min_n, max_n)
    assert exc.value.messages == [message]
