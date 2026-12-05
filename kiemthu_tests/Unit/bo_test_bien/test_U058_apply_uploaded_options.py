# U058 (apply_uploaded_options) — Bộ test Biên & Cận biên


import pytest


from i18nfield.strings import LazyI18nString


from pretalx.submission.domain.question import apply_uploaded_options


from tests.factories import AnswerFactory, AnswerOptionFactory, QuestionFactory


from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


def _opts(question):
    return [(str(o.answer), o.position) for o in question.options.order_by("position", "pk")]


@pytest.mark.django_db
@pytest.mark.parametrize('options, expected', [(['Only'], [('Only', 1)]), (['A', 'B'], [('A', 1), ('B', 2)])], ids=['U058-BB-07', 'U058-BB-08'])
def test_apply_uploaded_options_new(options, expected):
    question = QuestionFactory(variant="choices")
    apply_uploaded_options(question=question, options=options, replace=False)
    assert _opts(question) == expected
