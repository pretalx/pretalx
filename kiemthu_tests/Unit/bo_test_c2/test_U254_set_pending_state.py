# U254 (set_pending_state) — Bộ test Hộp trắng (C2)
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


def test_set_pending_state_branches(monkeypatch):
    sub, _, saves, _, _ = _make_submission(
        state=SubmissionStates.SUBMITTED, pending_state=None
    )
    slot_calls = []
    monkeypatch.setattr(
        submission_domain, "update_talk_slots", lambda s: slot_calls.append(s)
    )

    with pytest.raises(SubmissionError):
        submission_domain.set_pending_state(sub, SubmissionStates.SUBMITTED)

    # Non-accepted pending state -> no update_talk_slots
    submission_domain.set_pending_state(sub, SubmissionStates.REJECTED)
    assert sub.pending_state == SubmissionStates.REJECTED
    assert slot_calls == []

    # Accepted pending state -> calls update_talk_slots
    submission_domain.set_pending_state(sub, SubmissionStates.ACCEPTED)
    assert sub.pending_state == SubmissionStates.ACCEPTED
    assert slot_calls == [sub]
    assert len(saves) == 2
