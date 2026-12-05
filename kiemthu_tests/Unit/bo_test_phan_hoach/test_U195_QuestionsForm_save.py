# U195 (QuestionsForm.save) — Bộ test Phân hoạch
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
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


BERLIN = ZoneInfo("Europe/Berlin")

MIN = dt.datetime(2026, 1, 1, 10, 0, tzinfo=dt.UTC)

MAX = dt.datetime(2026, 1, 31, 18, 0, tzinfo=dt.UTC)

def _bool_q(required=False, default_answer=None):
    return SimpleNamespace(required=required, default_answer=default_answer)

def _dt_field(min_dt=None, max_dt=None, initial=None):
    question = SimpleNamespace(min_datetime=min_dt, max_datetime=max_dt, event=SimpleNamespace(tz=BERLIN))
    return _build_datetime(question=question, initial=initial, help_text="")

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

def _question_with(n):
    q = QuestionFactory(variant="choices")
    for _ in range(n):
        AnswerOptionFactory(question=q)
    return q

def _formset(mocker, valid=True, data=()):
    return mocker.MagicMock(is_valid=mocker.MagicMock(return_value=valid), cleaned_data=list(data))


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
