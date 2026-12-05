# U083 (available_submission_types_for_submitter) — Bộ test Hộp trắng (C2)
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


def test_available_submission_types_for_submitter_locked_instance():
    sub_types = _TypeQS()
    event = SimpleNamespace(
        submission_types=sub_types,
        cfp=SimpleNamespace(is_open=False, deadline=None),
    )
    instance = SimpleNamespace(
        _state=SimpleNamespace(adding=False),
        state=SubmissionStates.SUBMITTED,
        submission_type_id=5,
    )

    result, restricted = submission_domain.available_submission_types_for_submitter(
        event, instance=instance
    )

    assert restricted is False
    assert sub_types.calls == [("filter", {"pk": 5})]
    assert result is sub_types


def test_available_submission_types_for_submitter_access_code_branches():
    sub_types = _TypeQS()
    event = SimpleNamespace(
        submission_types=sub_types,
        cfp=SimpleNamespace(is_open=True, deadline=None),
    )

    # Access code with restricted submission_types
    code_with_types = SimpleNamespace(submission_types=_TypeQS(pks=(10, 11)))
    _, restricted = submission_domain.available_submission_types_for_submitter(
        event, access_code=code_with_types
    )
    assert restricted is True
    assert ("filter", {"pk__in": {10, 11}}) in sub_types.calls

    # Access code without restricted submission_types
    sub_types.calls.clear()
    code_empty = SimpleNamespace(submission_types=_TypeQS(pks=()))
    _, restricted = submission_domain.available_submission_types_for_submitter(
        event, access_code=code_empty
    )
    assert restricted is False
    assert ("filter", {"requires_access_code": False}) in sub_types.calls


def test_available_submission_types_for_submitter_deadlines_and_instance(monkeypatch):
    from datetime import datetime, timedelta, timezone

    anchor = datetime(2026, 6, 1, 12, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(submission_domain, "now", lambda: anchor)

    # Open deadline (None) + instance -> excludes past deadlines, includes instance type
    sub_types = _TypeQS(pks=(3,))
    event = SimpleNamespace(
        submission_types=sub_types,
        cfp=SimpleNamespace(is_open=True, deadline=None),
    )
    instance = SimpleNamespace(
        _state=SimpleNamespace(adding=False),
        state=SubmissionStates.SUBMITTED,
        submission_type_id=9,
    )
    submission_domain.available_submission_types_for_submitter(event, instance=instance)
    assert ("exclude", {"deadline__lt": anchor}) in sub_types.calls
    assert ("filter", {"pk__in": {3, 9}}) in sub_types.calls

    # Past global deadline -> filters deadline__gte=_now
    sub_types_past = _TypeQS(pks=(4,))
    event_past = SimpleNamespace(
        submission_types=sub_types_past,
        cfp=SimpleNamespace(is_open=True, deadline=anchor - timedelta(days=1)),
    )
    submission_domain.available_submission_types_for_submitter(event_past)
    assert ("filter", {"deadline__gte": anchor}) in sub_types_past.calls
