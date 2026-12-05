# U049 (set_submission_state) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.exceptions import SubmissionError
from pretalx.submission.domain import submission as submission_domain
from pretalx.submission.enums import SubmissionStates


pytestmark = pytest.mark.unit

def _make_submission(
    *,
    state=SubmissionStates.SUBMITTED,
    pending_state=None,
    adding=False,
    image=None,
    access_code=None,
    is_featured=True,
    submission_type_id=1,
):
    logs = []
    saves = []
    processed = []
    tags_set = []
    sub = SimpleNamespace(
        pk=42,
        event=SimpleNamespace(cfp=SimpleNamespace(is_open=True, deadline=None)),
        state=state,
        pending_state=pending_state,
        _state=SimpleNamespace(adding=adding),
        image=image,
        access_code=access_code,
        is_featured=is_featured,
        submission_type_id=submission_type_id,
        save=lambda **kwargs: saves.append(kwargs),
        log_action=lambda action, **kwargs: logs.append((action, kwargs)),
        process_image=lambda field: processed.append(field),
        tags=SimpleNamespace(set=lambda t: tags_set.append(list(t))),
    )
    return sub, logs, saves, processed, tags_set

class _TypeQS:
    def __init__(self, pks=(1, 2)):
        self._pks = pks
        self.calls = []

    def filter(self, **kwargs):
        self.calls.append(("filter", kwargs))
        return self

    def exclude(self, **kwargs):
        self.calls.append(("exclude", kwargs))
        return self

    def values_list(self, *args, **kwargs):
        return self._pks

    def exists(self):
        return bool(self._pks)


def test_set_submission_state_noop_when_same_state(monkeypatch):
    sub, _, _, _, _ = _make_submission(state=SubmissionStates.SUBMITTED)
    pending_calls = []
    monkeypatch.setattr(
        submission_domain,
        "set_pending_state",
        lambda s, state: pending_calls.append((s, state)),
    )

    submission_domain.set_submission_state(sub, SubmissionStates.SUBMITTED)

    assert pending_calls == [(sub, None)]


def test_set_submission_state_raises_on_veto(monkeypatch):
    sub, _, _, _, _ = _make_submission(state=SubmissionStates.SUBMITTED)
    monkeypatch.setattr(
        submission_domain,
        "before_submission_state_change",
        SimpleNamespace(
            send_robust=lambda *args, **kwargs: [(None, SubmissionError("blocked"))]
        ),
    )

    with pytest.raises(SubmissionError, match="blocked"):
        submission_domain.set_submission_state(sub, SubmissionStates.ACCEPTED)


@pytest.mark.parametrize(
    ("previous", "new_state", "expect_featured_clear", "expect_on_commit", "expect_mail", "expect_log"),
    (
        (SubmissionStates.DRAFT, SubmissionStates.SUBMITTED, False, False, False, False),
        (SubmissionStates.SUBMITTED, SubmissionStates.ACCEPTED, False, True, True, True),
        (SubmissionStates.CONFIRMED, SubmissionStates.ACCEPTED, False, True, False, True),
        (SubmissionStates.ACCEPTED, SubmissionStates.REJECTED, True, True, True, True),
    ),
)
def test_set_submission_state_transitions(
    monkeypatch,
    previous,
    new_state,
    expect_featured_clear,
    expect_on_commit,
    expect_mail,
    expect_log,
):
    sub, logs, saves, _, _ = _make_submission(state=previous, pending_state=new_state)
    on_commits = []
    mails = []
    signals = []
    invalidated = []

    monkeypatch.setattr(
        submission_domain,
        "before_submission_state_change",
        SimpleNamespace(send_robust=lambda *args, **kwargs: []),
    )
    monkeypatch.setattr(
        submission_domain,
        "submission_state_change",
        SimpleNamespace(send_robust=lambda *args, **kwargs: signals.append(kwargs)),
    )
    monkeypatch.setattr(submission_domain, "update_talk_slots", lambda s: None)
    monkeypatch.setattr(
        submission_domain.transaction,
        "on_commit",
        lambda fn: on_commits.append(fn) or fn(),
    )
    monkeypatch.setattr(
        submission_domain,
        "invalidate_unreleased_schedule_changes",
        lambda ev: invalidated.append(ev),
    )
    monkeypatch.setattr(
        submission_domain, "send_state_mail", lambda s: mails.append(s)
    )

    submission_domain.set_submission_state(
        sub, new_state, person="p1", orga=True, from_pending=True
    )

    assert sub.state == new_state
    assert sub.pending_state is None
    if expect_featured_clear:
        assert sub.is_featured is False
        assert saves == [{"update_fields": ["state", "pending_state", "is_featured"]}]
    else:
        assert saves == [{"update_fields": ["state", "pending_state"]}]
    assert bool(on_commits) is expect_on_commit
    assert bool(invalidated) is expect_on_commit
    assert bool(mails) is expect_mail
    assert bool(logs) is expect_log
    expected_old = None if previous == SubmissionStates.DRAFT else previous
    assert signals[0]["old_state"] == expected_old
