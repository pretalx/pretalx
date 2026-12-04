import datetime as dt
from types import SimpleNamespace
from zoneinfo import ZoneInfo

import pytest
from django import forms
from django.core.files.uploadedfile import SimpleUploadedFile
from i18nfield.strings import LazyI18nString

from pretalx.common.forms.validators import MaxDateTimeValidator, MinDateTimeValidator
from pretalx.submission.interfaces.forms import question as qforms
from pretalx.submission.interfaces.forms.question import (
    QuestionOrgaForm,
    QuestionsForm,
    _build_boolean,
    _build_datetime,
)
from pretalx.submission.models import Answer
from tests.factories import (
    AnswerOptionFactory,
    EventFactory,
    QuestionFactory,
    SpeakerFactory,
    SubmissionFactory,
)

BERLIN = ZoneInfo("Europe/Berlin")
MIN = dt.datetime(2026, 1, 1, 10, 0, tzinfo=dt.UTC)
MAX = dt.datetime(2026, 1, 31, 18, 0, tzinfo=dt.UTC)


# ---------- _build_boolean (U307) ----------


def _bool_q(required=False, default_answer=None):
    return SimpleNamespace(required=required, default_answer=default_answer)


@pytest.mark.parametrize(
    "required, default, initial, attrs, expected",
    [
        (True, None, "True", {"required": "required"}, True),
        (False, None, "true", {}, False),
        (False, "True", "", {}, True),
        (False, None, None, {}, False),
    ],
    ids=["U307-BB-01", "U307-BB-02", "U307-BB-03", "U307-BB-04"],
)
def test_build_boolean(required, default, initial, attrs, expected):
    field = _build_boolean(question=_bool_q(required, default), initial=initial, help_text="h")
    assert isinstance(field, forms.BooleanField)
    assert field.widget.attrs == attrs
    assert field.help_text == "h"
    assert field.initial is expected


# ---------- _build_datetime (U256) ----------


def _dt_field(min_dt=None, max_dt=None, initial=None):
    question = SimpleNamespace(min_datetime=min_dt, max_datetime=max_dt, event=SimpleNamespace(tz=BERLIN))
    return _build_datetime(question=question, initial=initial, help_text="")


def test_U256_BB_01():
    field = _dt_field()
    assert field.widget.attrs == {} and field.initial is None
    assert not any(isinstance(v, (MinDateTimeValidator, MaxDateTimeValidator)) for v in field.validators)


def test_U256_BB_02():
    field = _dt_field(MIN, MAX, initial="2026-01-15T10:00:00+00:00")
    assert field.widget.attrs["min"] == "2026-01-01T10:00:00+00:00"
    assert field.widget.attrs["max"] == "2026-01-31T18:00:00+00:00"
    assert sum(isinstance(v, (MinDateTimeValidator, MaxDateTimeValidator)) for v in field.validators) == 2
    assert field.initial == dt.datetime(2026, 1, 15, 11, 0, tzinfo=BERLIN)
    assert field.initial.tzinfo == BERLIN
    field.clean("2026-01-15T12:00:00Z")


@pytest.mark.xfail(reason="NGHI LỖI: chuỗi naive bị diễn giải theo timezone hệ thống", strict=True)
def test_U256_BB_03():
    field = _dt_field(initial="2026-03-01T10:00:00")
    assert field.initial == dt.datetime(2026, 3, 1, 10, 0, tzinfo=BERLIN)


def test_U256_BB_04():
    with pytest.raises(ValueError):
        _dt_field(initial="abc")


@pytest.mark.parametrize(
    "value, valid",
    [
        ("2025-12-31T00:00:00Z", False),
        ("2026-02-15T00:00:00Z", False),
        ("2026-01-01T10:00:00Z", True),
        ("2026-01-31T18:00:00Z", True),
        ("2026-01-01T09:59:59Z", False),
        ("2026-01-01T10:00:01Z", True),
        ("2026-01-31T17:59:59Z", True),
        ("2026-01-31T18:00:01Z", False),
    ],
    ids=[f"U256-BB-{i:02d}" for i in range(5, 13)],
)
def test_build_datetime_clean(value, valid):
    field = _dt_field(MIN, MAX)
    if valid:
        field.clean(value)
    else:
        with pytest.raises(forms.ValidationError):
            field.clean(value)


# ---------- QuestionsForm.save (U195) ----------


@pytest.mark.django_db
def test_U195_BB_01(mocker):
    spy = mocker.spy(qforms, "save_answer")
    q1 = QuestionFactory(target="submission")
    s1 = SubmissionFactory(event=q1.event)
    form = QuestionsForm(event=q1.event, submission=s1)
    form.cleaned_data = {f"question_{q1.pk}": "abc"}
    form.save()
    assert spy.call_args.kwargs["target_object"] == s1
    answer = Answer.objects.get(question=q1, submission=s1)
    assert answer.answer == "abc"
    assert form.fields[f"question_{q1.pk}"].answer == answer


@pytest.mark.django_db
def test_U195_BB_02():
    event = EventFactory()
    q1 = QuestionFactory(event=event, target="submission")
    q2 = QuestionFactory(event=event, target="speaker")
    s1 = SubmissionFactory(event=event)
    sp1, sp2 = SpeakerFactory(event=event), SpeakerFactory(event=event)
    form = QuestionsForm(event=event, submission=s1, speaker=sp1, target=None)
    form.cleaned_data = {f"question_{q1.pk}": "a", f"question_{q2.pk}": "b"}
    form.save(speaker=sp2)
    assert Answer.objects.get(question=q1).submission_id == s1.pk
    assert Answer.objects.get(question=q2).speaker_id == sp2.pk


@pytest.mark.django_db
def test_U195_BB_03():
    form = QuestionsForm(event=EventFactory())
    form.cleaned_data = {}
    form.save()
    assert Answer.objects.count() == 0


@pytest.mark.django_db
def test_U195_BB_04():
    q2 = QuestionFactory(target="speaker")
    form = QuestionsForm(event=q2.event, target="speaker")
    form.cleaned_data = {f"question_{q2.pk}": "x"}
    with pytest.raises(ValueError, match=f"Cannot save answer to question {q2.pk}: no speaker target object available."):
        form.save()


# ---------- QuestionOrgaForm.clean_options (U110) ----------


@pytest.fixture
def orga_form(db):
    def make(instance=None, formset=None):
        event = EventFactory()
        instance = instance or QuestionFactory.build(event=event, variant="choices")
        return QuestionOrgaForm(event=instance.event, instance=instance, option_formset=formset)

    return make


def _upload(content):
    data = content if isinstance(content, bytes) else content.encode()
    return SimpleUploadedFile("options.txt", data)


def test_U110_BB_01(orga_form):
    form = orga_form()
    form.cleaned_data = {"options": None}
    assert form.clean_options() is None


@pytest.mark.parametrize(
    "content, expected",
    [
        ('[{"en":"Yes","de":"Ja"},{"en":"No"}]',
         [LazyI18nString({"en": "Yes", "de": "Ja"}), LazyI18nString({"en": "No"})]),
        ("[]", []),
        ('{"en":"Yes"}', ['{"en":"Yes"}']),
        ('["a","b"]', ['["a","b"]']),
        ("Red\nGreen\nBlue", ["Red", "Green", "Blue"]),
        ("Red\n\n  Green  \nBlue\n", ["Red", "Green", "Blue"]),
        ("\n  \n", []),
        ("Only", ["Only"]),
    ],
    ids=["U110-BB-02", "U110-BB-03", "U110-BB-04", "U110-BB-05", "U110-BB-06",
         "U110-BB-07", "U110-BB-09", "U110-BB-10"],
)
def test_clean_options(orga_form, content, expected):
    form = orga_form()
    form.cleaned_data = {"options": _upload(content)}
    result = form.clean_options()
    assert [getattr(o, "data", o) for o in result] == [getattr(o, "data", o) for o in expected]
    assert [type(o) for o in result] == [type(o) for o in expected]


def test_U110_BB_08(orga_form):
    form = orga_form()
    form.cleaned_data = {"options": _upload(b"\xff\xfe\x00")}
    with pytest.raises(forms.ValidationError, match="Could not read file."):
        form.clean_options()


# ---------- QuestionOrgaForm._get_pending_option_count (U124) ----------


def _question_with(n):
    q = QuestionFactory(variant="choices")
    for _ in range(n):
        AnswerOptionFactory(question=q)
    return q


def _formset(mocker, valid=True, data=()):
    return mocker.MagicMock(is_valid=mocker.MagicMock(return_value=valid), cleaned_data=list(data))


@pytest.mark.parametrize(
    "n_options, options, replace, expected",
    [(3, ["a", "b"], True, 2), (3, None, False, 3), (3, [], False, 3), (3, ["a"], False, 4)],
    ids=["U124-BB-01", "U124-BB-03", "U124-BB-08", "U124-BB-10"],
)
def test_pending_option_count_saved(orga_form, n_options, options, replace, expected):
    form = orga_form(instance=_question_with(n_options))
    form.cleaned_data = {"options": options, "options_replace": replace}
    assert form._get_pending_option_count() == expected


def test_U124_BB_02(orga_form):
    form = orga_form()
    form.cleaned_data = {"options": ["a"], "options_replace": False}
    assert form._get_pending_option_count() == 1


def test_U124_BB_04(orga_form, mocker):
    form = orga_form(instance=_question_with(2), formset=_formset(mocker, valid=False))
    form.cleaned_data = {"options": None}
    assert form._get_pending_option_count() == 2


@pytest.mark.parametrize(
    "data, expected",
    [
        ([{"answer": "A"}, {"answer": "C"}], 2),
        ([{"answer": "A"}, {"answer": ""}], 1),
        ([{"answer": "A"}, {"answer": "B", "DELETE": True}], 1),
        ([{"answer": "A", "DELETE": True}, {"answer": "B", "DELETE": True}], 0),
    ],
    ids=["U124-BB-05", "U124-BB-06", "U124-BB-07", "U124-BB-09"],
)
def test_pending_option_count_formset(orga_form, mocker, data, expected):
    form = orga_form(formset=_formset(mocker, data=data))
    form.cleaned_data = {"options": None}
    assert form._get_pending_option_count() == expected
