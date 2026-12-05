# U114 (generic_event_prefetch) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.domain.queries import log as log_queries
from pretalx.event.models import Event
from pretalx.person.models import User
from pretalx.submission.models import Question, Submission


pytestmark = pytest.mark.unit

def _fake_model(name, fields):
    select_calls = []

    class _BaseManager:
        def select_related(self, *paths):
            select_calls.append(paths)
            return f"QS({name}:{','.join(paths)})"

    return SimpleNamespace(
        _meta=SimpleNamespace(fields=fields),
        _base_manager=_BaseManager(),
        _select_calls=select_calls,
    )


def test_generic_event_prefetch_collects_qualifying_and_supplementary_paths(
    monkeypatch,
):
    unrelated_model = _fake_model(
        "Unrelated",
        [
            SimpleNamespace(name="id", is_relation=False, related_model=None),
            SimpleNamespace(name="other", is_relation=True, related_model=object),
        ],
    )
    event_only_model = _fake_model(
        "EventOnly",
        [SimpleNamespace(name="event", is_relation=True, related_model=Event)],
    )
    submission_and_user_model = _fake_model(
        "SubmissionUser",
        [
            SimpleNamespace(
                name="submission", is_relation=True, related_model=Submission
            ),
            SimpleNamespace(name="user", is_relation=True, related_model=User),
        ],
    )
    question_model = _fake_model(
        "QuestionItem",
        [
            SimpleNamespace(
                name="question", is_relation=True, related_model=Question
            )
        ],
    )
    models = [
        unrelated_model,
        event_only_model,
        submission_and_user_model,
        question_model,
    ]
    monkeypatch.setattr(log_queries.apps, "get_models", lambda: models)

    ct_calls = []
    monkeypatch.setattr(
        log_queries.ContentType.objects,
        "get_for_models",
        lambda *m: ct_calls.append(m),
    )

    prefetch_calls = []

    def fake_generic_prefetch(lookup, querysets):
        prefetch_calls.append((lookup, querysets))
        return ("PREFETCH", lookup, querysets)

    monkeypatch.setattr(log_queries, "GenericPrefetch", fake_generic_prefetch)

    result = log_queries.generic_event_prefetch()

    assert ct_calls == [(event_only_model, submission_and_user_model, question_model)]
    assert result == (
        "PREFETCH",
        "content_object",
        [
            "QS(EventOnly:event__cfp)",
            "QS(SubmissionUser:submission__event__cfp,user)",
            "QS(QuestionItem:question__event__cfp)",
        ],
    )
    assert prefetch_calls[0][0] == "content_object"
