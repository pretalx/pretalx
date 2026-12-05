# U256 (_build_datetime) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('value, valid', [('2026-01-01T10:00:00Z', True), ('2026-01-31T18:00:00Z', True), ('2026-01-01T09:59:59Z', False), ('2026-01-01T10:00:01Z', True), ('2026-01-31T17:59:59Z', True), ('2026-01-31T18:00:01Z', False)], ids=['U256-BB-07', 'U256-BB-08', 'U256-BB-09', 'U256-BB-10', 'U256-BB-11', 'U256-BB-12'])
def test_build_datetime_clean(value, valid):
    field = _dt_field(MIN, MAX)
    if valid:
        field.clean(value)
    else:
        with pytest.raises(forms.ValidationError):
            field.clean(value)
