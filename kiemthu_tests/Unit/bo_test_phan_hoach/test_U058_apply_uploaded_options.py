# U058 (apply_uploaded_options) — Bộ test Phân hoạch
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
@pytest.mark.parametrize('options, expected', [(['A', 'A'], [('A', 1), ('A', 2)])], ids=['U058-BB-05'])
def test_apply_uploaded_options_new(options, expected):
    question = QuestionFactory(variant="choices")
    apply_uploaded_options(question=question, options=options, replace=False)
    assert _opts(question) == expected


@pytest.mark.django_db
def test_U058_BB_01():
    question = QuestionFactory(variant="choices")
    a = AnswerOptionFactory(question=question, answer="A", position=1)
    answer = AnswerFactory(question=question)
    apply_uploaded_options(question=question, options=["B"], replace=False)
    b = question.options.get(answer="B")
    assert b.position == 1 and b.identifier
    assert question.options.filter(pk=a.pk).exists()
    assert question.answers.filter(pk=answer.pk).exists()


@pytest.mark.django_db
def test_U058_BB_02():
    question = QuestionFactory(variant="choices")
    question.event.content_locales = ["en", "de"]
    question.event.locales = ["en", "de"]
    question.event.save()
    AnswerOptionFactory(question=question, answer={"en": "Yes", "de": "Ja"}, position=1)
    apply_uploaded_options(
        question=question, options=[LazyI18nString({"en": "Yes", "de": "Ja"})], replace=False
    )
    assert question.options.count() == 1
    assert question.options.first().position == 1


@pytest.mark.django_db
def test_U058_BB_03():
    question = QuestionFactory(variant="choices")
    a = AnswerOptionFactory(question=question, answer="A", position=1)
    b = AnswerOptionFactory(question=question, answer="B", position=2)
    apply_uploaded_options(question=question, options=["B", "A"], replace=False)
    a.refresh_from_db()
    b.refresh_from_db()
    assert question.options.count() == 2
    assert (b.position, a.position) == (1, 2)


@pytest.mark.django_db
def test_U058_BB_04():
    question = QuestionFactory(variant="choices")
    AnswerOptionFactory(question=question, answer="A")
    AnswerOptionFactory(question=question, answer="B")
    for _ in range(3):
        AnswerFactory(question=question)
    apply_uploaded_options(question=question, options=["X", "Y"], replace=True)
    assert question.answers.count() == 0
    assert _opts(question) == [("X", 1), ("Y", 2)]


@pytest.mark.django_db
def test_U058_BB_06():
    question = QuestionFactory(variant="choices")
    AnswerOptionFactory(question=question)
    AnswerOptionFactory(question=question)
    AnswerFactory(question=question)
    assert apply_uploaded_options(question=question, options=[], replace=True) is None
    assert question.options.count() == 2
    assert question.answers.count() == 1
