# U110 (QuestionOrgaForm.clean_options) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('content, expected', [('\n  \n', []), ('Only', ['Only'])], ids=['U110-BB-09', 'U110-BB-10'])
def test_clean_options(orga_form, content, expected):
    form = orga_form()
    form.cleaned_data = {"options": _upload(content)}
    result = form.clean_options()
    assert [getattr(o, "data", o) for o in result] == [getattr(o, "data", o) for o in expected]
    assert [type(o) for o in result] == [type(o) for o in expected]
