# U108 (questions_for_user) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db.models import Q
from pretalx.submission.domain.queries import question as question_queries
from pretalx.submission.enums import QuestionTarget


pytestmark = pytest.mark.unit

class _DummyQuery:
    def __init__(self, label):
        self.label = label
        self.filters = []
        self.all_called = False
        self.selected_related = None
        self.distinct_called = False

    def filter(self, *args, **kwargs):
        self.filters.append((args, kwargs))
        return self

    def all(self):
        self.all_called = True
        return self

    def select_related(self, *fields):
        self.selected_related = fields
        return self

    def distinct(self):
        self.distinct_called = True
        return self

def _make_event():
    all_qs = _DummyQuery("all_objects")
    default_qs = _DummyQuery("default")
    default_qs.none = lambda: "NONE"

    def questions(manager=None):
        if manager == "all_objects":
            return all_qs
        raise AssertionError(f"unexpected manager {manager}")

    # `event.questions` is both an attribute (`.filter`, `.none`) and callable (`(manager="all_objects")`)
    class _QuestionsAttr:
        def __call__(self, manager=None):
            return questions(manager=manager)

        def filter(self, *args, **kwargs):
            return default_qs.filter(*args, **kwargs)

        def none(self):
            return default_qs.none()

    return SimpleNamespace(questions=_QuestionsAttr()), all_qs, default_qs

class _AnswerQuery:
    def __init__(self, items):
        self._items = items

    def filter(self, **kwargs):
        return self

    def select_related(self, *fields):
        return self

    def prefetch_related(self, *fields):
        return self._items


@pytest.mark.parametrize(
    ("is_anonymous", "perms", "reviewer", "can_names", "expected_label"),
    (
        (False, set(), True, True, "all_objects"),
        (False, set(), True, False, "default"),
        (False, {"submission.update_question"}, False, False, "all_objects"),
        (False, {"submission.orga_list_question"}, False, False, "all_objects"),
        (False, {"submission.list_question"}, False, False, "default"),
        (True, {"submission.list_question"}, False, False, "default"),
    ),
)
def test_questions_for_user_branches(
    monkeypatch, is_anonymous, perms, reviewer, can_names, expected_label
):
    event, all_qs, default_qs = _make_event()
    monkeypatch.setattr(question_queries, "is_reviewer", lambda u, e: reviewer)
    monkeypatch.setattr(
        question_queries, "can_view_speaker_names", lambda u, e: can_names
    )
    user = SimpleNamespace(
        is_anonymous=is_anonymous,
        has_perm=lambda perm, ev: perm in perms,
        teams=SimpleNamespace(all=lambda: ["team-a"]),
    )

    result = question_queries.questions_for_user(event, user)

    expected = all_qs if expected_label == "all_objects" else default_qs
    assert result is expected
    assert result.selected_related == ("event", "event__cfp")
    assert result.distinct_called is True
    last_args, _ = result.filters[-1]
    assert isinstance(last_args[0], Q)


def test_questions_for_user_returns_none_without_permissions(monkeypatch):
    event, _, _ = _make_event()
    monkeypatch.setattr(question_queries, "is_reviewer", lambda u, e: False)
    user = SimpleNamespace(
        is_anonymous=True,
        has_perm=lambda perm, ev: False,
    )

    assert question_queries.questions_for_user(event, user) == "NONE"
