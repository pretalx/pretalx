# U038 (Submission.editable) — Bộ test Hộp trắng (C2)
from datetime import timedelta
from types import SimpleNamespace
import pytest
from django.core.exceptions import ObjectDoesNotExist
from django.utils.timezone import now
from pretalx.submission.enums import SubmissionStates
from pretalx.submission.models.submission import Submission


pytestmark = pytest.mark.unit

def _make_submission_for_editable(
    *,
    has_event=True,
    state=SubmissionStates.DRAFT,
    type_deadline=None,
    cfp_deadline=None,
    access_code=None,
    track_requires_code=False,
    has_track=True,
    type_requires_code=False,
    speakers_can_edit=True,
    active_review_phase=None,
):
    if not has_event:
        class _NoEvent:
            @property
            def event(self):
                raise ObjectDoesNotExist

        return _NoEvent()

    event = SimpleNamespace(
        cfp=SimpleNamespace(deadline=cfp_deadline),
        get_feature_flag=lambda name: speakers_can_edit
        if name == "speakers_can_edit_submissions"
        else False,
        active_review_phase=active_review_phase,
    )
    track = (
        SimpleNamespace(requires_access_code=track_requires_code) if has_track else None
    )
    submission_type = SimpleNamespace(
        deadline=type_deadline,
        requires_access_code=type_requires_code,
    )
    return SimpleNamespace(
        event=event,
        state=state,
        submission_type=submission_type,
        track=track,
        access_code=access_code,
    )


@pytest.mark.parametrize(
    (
        "deadline_delta",
        "access_code",
        "track_requires_code",
        "type_requires_code",
        "expected",
    ),
    (
        (timedelta(days=1), None, False, False, True),
        (timedelta(days=-1), None, False, False, False),
        (timedelta(days=-1), SimpleNamespace(time_valid=True), True, False, True),
        (timedelta(days=1), SimpleNamespace(time_valid=False), True, False, False),
        (timedelta(days=1), None, False, True, False),
    ),
)
def test_submission_editable_draft_branches(
    deadline_delta,
    access_code,
    track_requires_code,
    type_requires_code,
    expected,
):
    sub = _make_submission_for_editable(
        state=SubmissionStates.DRAFT,
        cfp_deadline=now() + deadline_delta,
        access_code=access_code,
        track_requires_code=track_requires_code,
        type_requires_code=type_requires_code,
    )

    assert bool(Submission.editable.func(sub)) is expected


@pytest.mark.parametrize(
    (
        "state",
        "speakers_can_edit",
        "deadline_delta",
        "active_review_phase",
        "expected",
    ),
    (
        (SubmissionStates.SUBMITTED, False, timedelta(days=1), None, False),
        (SubmissionStates.SUBMITTED, True, timedelta(days=1), None, True),
        (SubmissionStates.SUBMITTED, True, timedelta(days=-1), None, False),
        (
            SubmissionStates.SUBMITTED,
            True,
            timedelta(days=-1),
            SimpleNamespace(speakers_can_change_submissions=True),
            True,
        ),
        (
            SubmissionStates.SUBMITTED,
            True,
            timedelta(days=-1),
            SimpleNamespace(speakers_can_change_submissions=False),
            False,
        ),
        (SubmissionStates.ACCEPTED, True, timedelta(days=-1), None, True),
        (SubmissionStates.REJECTED, True, timedelta(days=1), None, False),
    ),
)
def test_submission_editable_non_draft_branches(
    state, speakers_can_edit, deadline_delta, active_review_phase, expected
):
    sub = _make_submission_for_editable(
        state=state,
        speakers_can_edit=speakers_can_edit,
        cfp_deadline=now() + deadline_delta,
        active_review_phase=active_review_phase,
    )

    assert bool(Submission.editable.func(sub)) is expected
