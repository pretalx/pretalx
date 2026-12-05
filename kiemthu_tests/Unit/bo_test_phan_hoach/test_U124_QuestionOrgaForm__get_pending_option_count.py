# U124 (QuestionOrgaForm._get_pending_option_count) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('n_options, options, replace, expected', [(3, ['a', 'b'], True, 2), (3, None, False, 3)], ids=['U124-BB-01', 'U124-BB-03'])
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


@pytest.mark.parametrize('data, expected', [([{'answer': 'A'}, {'answer': 'C'}], 2), ([{'answer': 'A'}, {'answer': ''}], 1), ([{'answer': 'A'}, {'answer': 'B', 'DELETE': True}], 1)], ids=['U124-BB-05', 'U124-BB-06', 'U124-BB-07'])
def test_pending_option_count_formset(orga_form, mocker, data, expected):
    form = orga_form(formset=_formset(mocker, data=data))
    form.cleaned_data = {"options": None}
    assert form._get_pending_option_count() == expected
