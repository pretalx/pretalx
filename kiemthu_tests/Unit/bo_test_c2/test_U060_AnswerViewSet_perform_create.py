# U060 (AnswerViewSet.perform_create) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db import transaction
from pretalx.api.views import question as question_views
from pretalx.submission.models import QuestionVariant


pytestmark = pytest.mark.unit

class _DummyAnswerOptionQuery:
    def __init__(self):
        self.filter_kwargs = None
        self.select_related_args = None
        self.prefetch_calls = []

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        return self

    def select_related(self, *fields):
        self.select_related_args = fields
        return self

    def prefetch_related(self, *fields):
        self.prefetch_calls.append(fields)
        return self


@pytest.mark.parametrize(
    ("variant", "data_extra", "expected_value"),
    (
        (QuestionVariant.CHOICES, {"options": ["opt-1"]}, "opt-1"),
        (QuestionVariant.CHOICES, {"options": []}, None),
        (QuestionVariant.MULTIPLE, {"options": ["opt-1", "opt-2"]}, ["opt-1", "opt-2"]),
        (QuestionVariant.FILE, {"answer_file": "file-obj", "answer": "ignored"}, "file-obj"),
        (QuestionVariant.FILE, {"answer_file": None, "answer": "fallback"}, "fallback"),
        (QuestionVariant.TEXT, {"answer": "plain text"}, "plain text"),
    ),
)
def test_answer_perform_create_variants_and_new_answer_logging(
    monkeypatch, variant, data_extra, expected_value
):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)

    log_calls = []
    saved_calls = []
    log_parent = SimpleNamespace(
        log_action=lambda action, **kwargs: log_calls.append((action, kwargs))
    )
    question = SimpleNamespace(
        pk=42,
        variant=variant,
        answers=SimpleNamespace(
            filter=lambda **kwargs: SimpleNamespace(first=lambda: None)
        ),
    )
    submission = SimpleNamespace(pk=7)

    def fake_save_answer(*, question, value, target_object, existing):
        saved_calls.append((question, value, target_object, existing))
        return SimpleNamespace(answer_string="new-str", log_parent=log_parent)

    monkeypatch.setattr(question_views, "save_answer", fake_save_answer)

    view = question_views.AnswerViewSet()
    user = SimpleNamespace(pk=99)
    view.request = SimpleNamespace(user=user)
    serializer = SimpleNamespace(
        validated_data={"question": question, "submission": submission, **data_extra},
        instance=None,
    )

    view.perform_create(serializer)

    assert saved_calls == [(question, expected_value, submission, None)]
    assert serializer.instance.answer_string == "new-str"
    assert log_calls == [
        (
            ".update",
            {
                "person": user,
                "orga": True,
                "old_data": None,
                "new_data": {"question-42": "new-str"},
            },
        )
    ]


@pytest.mark.parametrize(
    ("old_answer", "new_answer", "should_log"),
    (
        ("old-str", "new-str", True),
        ("same-str", "same-str", False),
    ),
)
def test_answer_perform_create_existing_answer_logging(
    monkeypatch, old_answer, new_answer, should_log
):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)

    log_calls = []
    log_parent = SimpleNamespace(
        log_action=lambda action, **kwargs: log_calls.append((action, kwargs))
    )
    existing = SimpleNamespace(answer_string=old_answer)
    question = SimpleNamespace(
        pk=5,
        variant=QuestionVariant.TEXT,
        answers=SimpleNamespace(
            filter=lambda **kwargs: SimpleNamespace(first=lambda: existing)
        ),
    )

    monkeypatch.setattr(
        question_views,
        "save_answer",
        lambda **kwargs: SimpleNamespace(
            answer_string=new_answer, log_parent=log_parent
        ),
    )

    view = question_views.AnswerViewSet()
    user = SimpleNamespace(pk=10)
    view.request = SimpleNamespace(user=user)
    serializer = SimpleNamespace(
        validated_data={"question": question, "speaker": SimpleNamespace(pk=3), "answer": new_answer},
        instance=None,
    )

    view.perform_create(serializer)

    if should_log:
        assert log_calls == [
            (
                ".update",
                {
                    "person": user,
                    "orga": True,
                    "old_data": {"question-5": old_answer},
                    "new_data": {"question-5": new_answer},
                },
            )
        ]
    else:
        assert log_calls == []
