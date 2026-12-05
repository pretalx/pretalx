# U192 (shred_user) — Bộ test Hộp trắng (C2)
from contextlib import nullcontext
from types import SimpleNamespace
import pytest
from django.db.transaction import Atomic
from pretalx.common.exceptions import UserDeletionError
from pretalx.person.domain import user as user_domain


pytestmark = pytest.mark.unit

def _patch_shred_deps(
    monkeypatch,
    *,
    has_submission=False,
    has_speaker_answer=False,
    has_submission_answer=False,
    review_answers=None,
):
    monkeypatch.setattr(Atomic, "__enter__", lambda self: self)
    monkeypatch.setattr(Atomic, "__exit__", lambda self, *args: False)
    monkeypatch.setattr(user_domain, "scopes_disabled", lambda: nullcontext())
    monkeypatch.setattr(
        user_domain,
        "Submission",
        SimpleNamespace(
            all_objects=SimpleNamespace(
                filter=lambda **kwargs: SimpleNamespace(exists=lambda: has_submission)
            )
        ),
    )

    def answer_filter(**kwargs):
        if "speaker__user" in kwargs:
            return SimpleNamespace(exists=lambda: has_speaker_answer)
        if "submission__speakers__user" in kwargs:
            return SimpleNamespace(exists=lambda: has_submission_answer)
        if "review__user" in kwargs:
            return SimpleNamespace(
                select_related=lambda *args: list(review_answers or [])
            )
        raise AssertionError(f"Unexpected Answer.objects.filter kwargs: {kwargs}")

    monkeypatch.setattr(
        user_domain,
        "Answer",
        SimpleNamespace(objects=SimpleNamespace(filter=answer_filter)),
    )


@pytest.mark.parametrize(
    ("has_submission", "has_teams", "has_speaker_answer", "has_submission_answer"),
    (
        (True, False, False, False),
        (False, True, False, False),
        (False, False, True, False),
        (False, False, False, True),
    ),
)
def test_shred_user_raises_when_user_has_linked_records(
    monkeypatch,
    has_submission,
    has_teams,
    has_speaker_answer,
    has_submission_answer,
):
    _patch_shred_deps(
        monkeypatch,
        has_submission=has_submission,
        has_speaker_answer=has_speaker_answer,
        has_submission_answer=has_submission_answer,
    )
    user = SimpleNamespace(
        email="blocked@example.com",
        teams=SimpleNamespace(exists=lambda: has_teams),
    )

    with pytest.raises(UserDeletionError, match="blocked@example.com"):
        user_domain.shred_user(user)


def test_shred_user_deletes_actions_files_review_answers_feedback_and_user(
    monkeypatch,
):
    events = []

    class DummyAnswer:
        def __init__(self, pk):
            self.pk = pk

        def delete(self, **kwargs):
            events.append(("answer_delete", self.pk, kwargs))

    _patch_shred_deps(monkeypatch, review_answers=[DummyAnswer(1), DummyAnswer(2)])
    monkeypatch.setattr(
        user_domain,
        "actions_by",
        lambda u: SimpleNamespace(
            update=lambda **kwargs: events.append(("actions_by_update", kwargs))
        ),
    )
    monkeypatch.setattr(
        user_domain,
        "Feedback",
        SimpleNamespace(
            objects=SimpleNamespace(
                filter=lambda **kwargs: SimpleNamespace(
                    delete=lambda: events.append(("feedback_delete", kwargs))
                )
            )
        ),
    )
    monkeypatch.setattr(
        user_domain,
        "delete_user_signal",
        SimpleNamespace(
            send=lambda sender, **kwargs: events.append(("signal", sender, kwargs))
        ),
    )

    user = SimpleNamespace(
        email="clean@example.com",
        teams=SimpleNamespace(exists=lambda: False),
        logged_actions=lambda: SimpleNamespace(
            delete=lambda: events.append(("logged_actions_delete",))
        ),
        delete_files=lambda: events.append(("delete_files",)),
        delete=lambda: events.append(("user_delete",)),
    )

    user_domain.shred_user(user)

    assert events == [
        ("logged_actions_delete",),
        ("actions_by_update", {"person": None}),
        ("delete_files",),
        ("answer_delete", 1, {"skip_log": True}),
        ("answer_delete", 2, {"skip_log": True}),
        ("feedback_delete", {"speaker__user": user}),
        ("signal", None, {"user": user, "db_delete": True}),
        ("user_delete",),
    ]
