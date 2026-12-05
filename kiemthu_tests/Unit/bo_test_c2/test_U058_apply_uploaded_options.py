# U058 (apply_uploaded_options) — Bộ test Hộp trắng (C2)
from contextlib import nullcontext
from types import SimpleNamespace
import pytest
from i18nfield.strings import LazyI18nString
from pretalx.submission.domain import question as question_domain


pytestmark = pytest.mark.unit


def test_apply_uploaded_options_returns_early_for_empty_options():
    question = SimpleNamespace(
        answers=SimpleNamespace(all=lambda: pytest.fail("should not touch answers")),
        options=SimpleNamespace(all=lambda: pytest.fail("should not touch options")),
    )

    assert question_domain.apply_uploaded_options(
        question=question, options=[], replace=False
    ) is None


def test_apply_uploaded_options_replaces_answers_and_options(monkeypatch):
    monkeypatch.setattr(
        question_domain.transaction, "atomic", lambda: nullcontext()
    )
    deleted = []
    created = []

    class _Answers:
        def all(self):
            return SimpleNamespace(delete=lambda: deleted.append("answers"))

    class _Options:
        def all(self):
            return SimpleNamespace(delete=lambda: deleted.append("options"))

        def create(self, **kwargs):
            created.append(kwargs)

    question = SimpleNamespace(answers=_Answers(), options=_Options())

    question_domain.apply_uploaded_options(
        question=question, options=["Alpha", "Beta"], replace=True
    )

    assert deleted == ["answers", "options"]
    assert created == [
        {"answer": "Alpha", "position": 1},
        {"answer": "Beta", "position": 2},
    ]


def test_apply_uploaded_options_merges_multilingual_i18n_options(monkeypatch):
    existing_same = SimpleNamespace(answer="Opt A", position=1)
    existing_moved = SimpleNamespace(answer="Opt B", position=5)
    created = []
    updated = []

    fake_answer_option = SimpleNamespace(
        generate_unique_codes=lambda count, question: [f"C{i}" for i in range(count)],
        objects=SimpleNamespace(
            bulk_create=lambda objs: created.extend(objs),
            bulk_update=lambda objs, fields: updated.append((objs, fields)),
        ),
    )

    def _make_option(**kwargs):
        return SimpleNamespace(**kwargs)

    fake_answer_option_cls = type(
        "FakeAnswerOption",
        (),
        {
            "__init__": lambda self, **kwargs: self.__dict__.update(kwargs),
            "generate_unique_codes": staticmethod(
                lambda count, question: [f"C{i}" for i in range(count)]
            ),
            "objects": fake_answer_option.objects,
        },
    )
    monkeypatch.setattr(question_domain, "AnswerOption", fake_answer_option_cls)

    question = SimpleNamespace(
        event=SimpleNamespace(is_multilingual=True, locale="en"),
        options=SimpleNamespace(all=lambda: [existing_same, existing_moved]),
    )
    options = [
        LazyI18nString({"en": "Opt A"}),
        LazyI18nString({"en": "Opt B"}),
        LazyI18nString({"en": "Opt C"}),
    ]

    question_domain.apply_uploaded_options(
        question=question, options=options, replace=False
    )

    assert existing_same.position == 1
    assert existing_moved.position == 2
    assert len(created) == 1
    assert created[0].position == 3
    assert created[0].identifier == "C0"
    assert updated == [([existing_moved], ["position"])]


def test_apply_uploaded_options_monolingual_with_only_existing_options_in_place(
    monkeypatch,
):
    existing = SimpleNamespace(answer=LazyI18nString({"en": "Only"}), position=1)
    created = []
    updated = []

    fake_answer_option_cls = type(
        "FakeAnswerOption",
        (),
        {
            "generate_unique_codes": staticmethod(
                lambda count, question: pytest.fail("should not generate codes")
            ),
            "objects": SimpleNamespace(
                bulk_create=lambda objs: created.extend(objs),
                bulk_update=lambda objs, fields: updated.append((objs, fields)),
            ),
        },
    )
    monkeypatch.setattr(question_domain, "AnswerOption", fake_answer_option_cls)

    question = SimpleNamespace(
        event=SimpleNamespace(is_multilingual=False, locale="en"),
        options=SimpleNamespace(all=lambda: [existing]),
    )

    question_domain.apply_uploaded_options(
        question=question, options=["Only"], replace=False
    )

    assert created == []
    assert updated == [([], ["position"])]
